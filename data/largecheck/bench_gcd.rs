// Benchmark only: polynomial gcd over F2 for the AR20 prime polynomials.
use std::env;
use std::time::Instant;

fn sieve(n: usize) -> Vec<u32> {
    let mut is = vec![true; n + 1];
    is[0] = false;
    if n >= 1 { is[1] = false; }
    let mut i = 2usize;
    while i * i <= n {
        if is[i] {
            let mut j = i * i;
            while j <= n { is[j] = false; j += i; }
        }
        i += 1;
    }
    (2..=n).filter(|&i| is[i]).map(|i| i as u32).collect()
}

#[inline(always)]
fn deg_len(a: &[u64], la: usize) -> i64 {
    let w = a[la - 1];
    (la as i64 - 1) * 64 + (63 - w.leading_zeros() as i64)
}

#[inline(always)]
fn xor_shift(dst: &mut [u64], src: &[u64], slen: usize, sh: usize) {
    let ws = sh >> 6;
    let bs = sh & 63;
    if bs == 0 {
        for i in 0..slen { dst[ws + i] ^= src[i]; }
    } else {
        let mut carry = 0u64;
        for i in 0..slen {
            let v = src[i];
            dst[ws + i] ^= (v << bs) | carry;
            carry = v >> (64 - bs);
        }
        if carry != 0 { dst[ws + slen] ^= carry; }
    }
}

// Euclidean gcd, destructive on the two buffers (both allocated equally long).
fn gcd_poly(mut a: Vec<u64>, mut b: Vec<u64>) -> Vec<u64> {
    let mut la = a.len();
    let mut lb = b.len();
    while la > 0 && a[la - 1] == 0 { la -= 1; }
    while lb > 0 && b[lb - 1] == 0 { lb -= 1; }
    loop {
        if lb == 0 {
            a.truncate(la);
            return a;
        }
        let mut da = deg_len(&a, la);
        let mut db = deg_len(&b, lb);
        if da < db {
            std::mem::swap(&mut a, &mut b);
            std::mem::swap(&mut la, &mut lb);
            std::mem::swap(&mut da, &mut db);
        }
        while da >= db {
            xor_shift(&mut a, &b, lb, (da - db) as usize);
            while la > 0 && a[la - 1] == 0 { la -= 1; }
            if la == 0 { break; }
            da = deg_len(&a, la);
        }
        std::mem::swap(&mut a, &mut b);
        std::mem::swap(&mut la, &mut lb);
    }
}

fn reverse_poly(a: &[u64], d: usize) -> Vec<u64> {
    let nbits = d + 1;
    let nwords = (nbits + 63) / 64;
    let mut rev = vec![0u64; nwords + 1];
    for i in 0..nwords { rev[i] = a[nwords - 1 - i].reverse_bits(); }
    let pad = nwords * 64 - nbits;
    let mut out;
    if pad == 0 {
        out = rev;
    } else {
        out = vec![0u64; nwords + 1];
        for i in 0..nwords {
            out[i] = rev[i] >> pad;
            if i + 1 < nwords { out[i] |= rev[i + 1] << (64 - pad); }
        }
    }
    // trim
    let mut l = out.len();
    while l > 0 && out[l - 1] == 0 { l -= 1; }
    out.truncate(l);
    out
}

fn main() {
    let args: Vec<String> = env::args().collect();
    let start: usize = args.get(1).map(|s| s.parse().unwrap()).unwrap_or(17001);
    let end: usize = args.get(2).map(|s| s.parse().unwrap()).unwrap_or(17100);
    let n = end;
    let x = n as f64;
    let mut bound = if n < 6 { 20 } else { ((x * (x.ln() + (x.ln()).ln().max(0.1))) * 1.3) as usize + 1000 };
    let primes = loop {
        let ps = sieve(bound);
        if ps.len() >= n { break ps; }
        bound *= 2;
    };
    let mut a = vec![0u64; 0];
    // build up to start-1
    for idx in 1..start {
        let e = ((primes[idx] as usize) - 3) / 2;
        let need = e / 64 + 1;
        if a.len() < need { a.resize(need, 0); }
        a[e >> 6] |= 1u64 << (e & 63);
    }
    let mut t0 = Instant::now();
    let mut total = 0f64;
    let mut maxh = 0usize;
    for m in start..=end {
        let d = ((primes[m - 1] as usize) - 3) / 2;
        let need = d / 64 + 1;
        if a.len() < need { a.resize(need, 0); }
        let e = d;
        a[e >> 6] |= 1u64 << (e & 63);
        let nwords = (d + 1 + 63) / 64;
        let mut acap = a.clone();
        acap.resize(nwords + 2, 0);
        let rev = reverse_poly(&a, d);
        let mut rcap = rev.clone();
        rcap.resize(nwords + 2, 0);
        let tg = Instant::now();
        let hpoly = gcd_poly(acap, rcap);
        let dt = tg.elapsed().as_secs_f64();
        total += dt;
        let h = hpoly.len() * 64 - hpoly.last().map(|w| w.leading_zeros() as usize).unwrap_or(0) - 1;
        // note: h = (len-1)*64 + (63-lz) = len*64-1-lz
        if h > maxh { maxh = h; }
        println!("{} {} {:.6}", m, h, dt);
        let _ = d;
    }
    eprintln!("m {}..{} gcd_time {:.3}s wall {:.3}s maxh {}", start, end, total, t0.elapsed().as_secs_f64(), maxh);
}
