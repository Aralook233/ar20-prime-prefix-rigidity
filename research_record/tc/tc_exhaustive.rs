// Exhaustive TC checker over all t-complete S for true prime-exponent targets t <= TMAX.
// Usage: tc_exhaustive.exe TMAX
use std::time::Instant;

fn sieve(n: usize) -> Vec<bool> {
    let mut s = vec![true; n + 1];
    s[0] = false;
    if n >= 1 { s[1] = false; }
    let mut i = 2;
    while i * i <= n {
        if s[i] {
            let mut j = i * i;
            while j <= n { s[j] = false; j += i; }
        }
        i += 1;
    }
    s
}

fn allowed(x: usize) -> bool {
    for &q in &[3usize, 5, 7, 11] {
        let r = (q - 3) / 2;
        if x > r && x % q == r { return false; }
    }
    true
}

const W: usize = 5; // up to 320 coordinates

#[inline]
fn top_bit(r: &[u64; W]) -> Option<usize> {
    let mut w = W;
    while w > 0 {
        w -= 1;
        if r[w] != 0 {
            return Some(w * 64 + 63 - r[w].leading_zeros() as usize);
        }
    }
    None
}

fn rank_of_rows(rows: &[[u64; W]], n: usize) -> usize {
    // basis indexed by pivot position
    let mut basis: Vec<[u64; W]> = vec![[0u64; W]; n];
    let mut rank = 0usize;
    for &row in rows.iter() {
        let mut r = row;
        while let Some(p) = top_bit(&r) {
            if basis[p].iter().all(|&x| x == 0) {
                basis[p] = r;
                rank += 1;
                break;
            }
            let b = basis[p];
            for i in 0..W { r[i] ^= b[i]; }
        }
    }
    rank
}

fn main() {
    let args: Vec<String> = std::env::args().collect();
    let tmax: usize = args.get(1).and_then(|s| s.parse().ok()).unwrap_or(280);
    let tstart: usize = args.get(2).and_then(|s| s.parse().ok()).unwrap_or(56);
    let sieve = sieve(2 * tmax + 10);
    let t0 = Instant::now();
    let mut total_subsets: u64 = 0;
    let mut total_targets = 0u64;
    let mut fails = 0u64;
    for t in tstart..=tmax {
        if !sieve[2 * t + 3] { continue; }
        let mut b: Vec<usize> = Vec::new();
        let mut c: Vec<usize> = Vec::new();
        for x in 0..t {
            if sieve[2 * x + 3] { b.push(x); }
            else if allowed(x) { c.push(x); }
        }
        let nb = b.len();
        let nc = c.len();
        let total: u64 = 1u64 << nc;
        total_subsets += total;
        total_targets += 1;
        if nb + nc > 320 || nc > 26 {
            println!("SKIP t={} nb={} nc={} (too many subsets/bits)", t, nb, nc);
            continue;
        }
        // For each mask enumerate S sorted.
        for mask in 0..total {
            let n = nb + mask.count_ones() as usize;
            // build sorted S
            let mut s: Vec<usize> = Vec::with_capacity(n);
            // merge: iterate values 0..t
            let mut ci = 0usize;
            let mut bi = 0usize;
            for v in 0..t {
                if bi < nb && b[bi] == v { s.push(v); bi += 1; }
                else if ci < nc && c[ci] == v {
                    if (mask >> ci) & 1 == 1 { s.push(v); }
                    ci += 1;
                }
            }
            let dmax = *s.last().unwrap();
            // rows by distance
            let mut rows: Vec<[u64; W]> = vec![[0u64; W]; dmax + 1];
            for i in 0..n {
                let si = s[i];
                let (wi, bii) = (i / 64, i % 64);
                for j in (i + 1)..n {
                    let d = s[j] - si;
                    rows[d][wi] ^= 1u64 << bii;
                    rows[d][s[j] / 64] ^= 1u64 << (s[j] % 64);
                }
            }
            // membership of t-k in S: two-pointer over s with t-k descending
            let mut kept: Vec<[u64; W]> = Vec::new();
            let mut idx = n; // s[idx-1] is next candidate below
            for k in 1..=dmax {
                // check whether t-k in S
                let v = t - k;
                while idx > 0 && s[idx - 1] > v { idx -= 1; }
                let in_s = idx > 0 && s[idx - 1] == v;
                if !in_s {
                    kept.push(rows[k]);
                } else {
                    // idx stays at this element (could be reused? t-k strictly decreasing so after v passes we'll decrement next time via while)
                }
            }
            let r = rank_of_rows(&kept, n);
            if r != n - 1 {
                fails += 1;
                println!("FAIL t={} mask={} n={} D={} rank={} n-1={}", t, mask, n, dmax, r, n - 1);
                // print S
                print!("S=");
                for &v in &s { print!("{} ", v); }
                println!();
                if fails > 20 { println!("too many fails, stopping"); return; }
            }
        }
        println!("t={} done subsets={} nb={} nc={} elapsed={:.1}s cumulative_subsets={} fails={}",
                 t, total, nb, nc, t0.elapsed().as_secs_f64(), total_subsets, fails);
    }
    println!("ALL DONE targets={} subsets={} fails={} time={:.1}s", total_targets, total_subsets, fails, t0.elapsed().as_secs_f64());
}
