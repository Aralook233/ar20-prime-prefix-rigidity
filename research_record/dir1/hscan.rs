// Fast h-only scan for the AR20 prime polynomial.
// h(m) = deg gcd(A_m, reverse(A_m)) over F2, A_m = sum_{odd primes p<=p_m} X^{(p-3)/2}.
// Usage: hscan N [threads] [chunksize] [outfile]
// m ranges over 9..=N (N = number of primes counting 2, i.e. p_N is last prime).
// Read-only on the platform; writes only outfile.
use std::env;
use std::fs::File;
use std::io::{BufWriter, Write};
use std::sync::atomic::{AtomicUsize, Ordering};
use std::sync::{Arc, Mutex};
use std::thread;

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

#[inline]
fn trim(v: &mut Vec<u64>) {
    while let Some(&0) = v.last() { v.pop(); }
}
#[inline]
fn deg(v: &[u64]) -> i64 {
    match v.last() {
        None => -1,
        Some(&w) => (v.len() as i64 - 1) * 64 + (63 - w.leading_zeros() as i64),
    }
}
#[inline]
fn xor_shift(dst: &mut Vec<u64>, src: &[u64], sh: usize) {
    let ws = sh >> 6;
    let bs = sh & 63;
    if bs == 0 {
        for i in 0..src.len() { dst[ws + i] ^= src[i]; }
    } else {
        let mut carry = 0u64;
        for i in 0..src.len() {
            let v = src[i];
            dst[ws + i] ^= (v << bs) | carry;
            carry = v >> (64 - bs);
        }
        if carry != 0 {
            if ws + src.len() < dst.len() { dst[ws + src.len()] ^= carry; }
            else { panic!("xor_shift overflow"); }
        }
    }
}
// degree of gcd(a,b), a,b little-endian u64 polynomials. Consumes a,b.
fn gcddeg(mut a: Vec<u64>, mut b: Vec<u64>) -> usize {
    trim(&mut a);
    trim(&mut b);
    while !b.is_empty() {
        if deg(&a) < deg(&b) { std::mem::swap(&mut a, &mut b); }
        let db = deg(&b);
        loop {
            let da = deg(&a);
            if da < db { break; }
            xor_shift(&mut a, &b, (da - db) as usize);
            trim(&mut a);
            if a.is_empty() { break; }
        }
        std::mem::swap(&mut a, &mut b);
    }
    deg(&a) as usize
}

// reverse of a polynomial of degree D (bits D..0), result trimmed
fn reverse_poly(a: &[u64], d: usize) -> Vec<u64> {
    let nbits = d + 1;
    let nwords = (nbits + 63) / 64;
    let mut rev = vec![0u64; nwords];
    for i in 0..nwords { rev[i] = a[nwords - 1 - i].reverse_bits(); }
    let pad = nwords * 64 - nbits;
    let mut out;
    if pad == 0 {
        out = rev;
    } else {
        out = vec![0u64; nwords];
        for i in 0..nwords {
            out[i] = rev[i] >> pad;
            if i + 1 < nwords { out[i] |= rev[i + 1] << (64 - pad); }
        }
        trim(&mut out);
    }
    out
}

fn main() {
    let args: Vec<String> = env::args().collect();
    let n: usize = args.get(1).map(|s| s.parse().unwrap()).expect("N");
    let nthr: usize = args.get(2).map(|s| s.parse().unwrap()).unwrap_or(1);
    let chunksize: usize = args.get(3).map(|s| s.parse().unwrap()).unwrap_or(200);
    let outfile: String = args.get(4).cloned().unwrap_or_else(|| "hvals.txt".to_string());
    // sieve bound: enough for the n-th prime (n up to a few 10^6)
    let mut bound: usize;
    if n < 6 { bound = 20; }
    else {
        let x = n as f64;
        bound = ((x * (x.ln() + (x.ln()).ln().max(0.1))) * 1.15) as usize + 100;
        loop {
            // count primes <= bound quickly by a partial sieve
            let ps = sieve(bound);
            if ps.len() >= n { break; }
            bound = bound * 2;
        }
    }
    let primes = sieve(bound);
    assert!(primes.len() >= n, "sieve bound too small: {} < {}", primes.len(), n);
    let primes = Arc::new(primes);
    let nchunks = (n - 8 + chunksize - 1) / chunksize;
    let next = Arc::new(AtomicUsize::new(0));
    let results: Arc<Mutex<Vec<(u32, u32)>>> = Arc::new(Mutex::new(Vec::new()));
    let t0 = std::time::Instant::now();
    thread::scope(|scope| {
        for _t in 0..nthr {
            let primes = primes.clone();
            let next = next.clone();
            let results = results.clone();
            scope.spawn(move || {
                let mut local: Vec<(u32, u32)> = Vec::new();
                loop {
                    let ci = next.fetch_add(1, Ordering::SeqCst);
                    if ci >= nchunks { break; }
                    let lo = 9 + ci * chunksize;
                    let hi = std::cmp::min(n, lo + chunksize - 1);
                    if lo > hi { continue; }
                    let dlo = ((primes[lo - 1] as usize) - 3) / 2;
                    let mut a: Vec<u64> = vec![0u64; dlo / 64 + 1];
                    for idx in 1..lo {
                        let p = primes[idx] as usize;
                        let e = (p - 3) / 2;
                        a[e >> 6] |= 1u64 << (e & 63);
                    }
                    trim(&mut a);
                    assert_eq!(deg(&a) as usize, dlo);
                    for m in lo..=hi {
                        let d = ((primes[m - 1] as usize) - 3) / 2;
                        debug_assert_eq!(deg(&a) as usize, d);
                        let r = reverse_poly(&a, d);
                        let h = gcddeg(a.clone(), r);
                        local.push((m as u32, h as u32));
                        if m < hi {
                            let p = primes[m] as usize; // p_{m+1}, the next odd prime
                            let e = (p - 3) / 2;
                            let need = e / 64 + 1;
                            if a.len() < need { a.resize(need, 0); }
                            a[e >> 6] |= 1u64 << (e & 63);
                        }
                    }
                }
                results.lock().unwrap().extend(local);
            });
        }
    });
    let mut v = results.lock().unwrap().clone();
    v.sort();
    let mut f = BufWriter::new(File::create(&outfile).expect("create outfile"));
    for (m, h) in &v { writeln!(f, "{} {}", m, h).unwrap(); }
    drop(f);
    let mut maxh = 0u32; let mut maxm = 0u32; let mut recs: Vec<(u32,u32)> = Vec::new();
    for &(m,h) in &v {
        if h > maxh { maxh = h; maxm = m; recs.push((m,h)); }
    }
    eprintln!("N={} hmax={} at m={} time={:.2}s records={:?}", n, maxh, maxm, t0.elapsed().as_secs_f64(), recs);
}
