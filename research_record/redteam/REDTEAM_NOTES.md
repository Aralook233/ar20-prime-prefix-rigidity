# AR20 red-team notes (ar20-redteam)

Work dir: `F:\GoldBach\markel-lean\ar20_work\redteam` (new files only; archive untouched).
Bundled python used: `C:\Users\German\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe`
(has numpy, no sympy). `py -3` has sympy but no numpy.

## Equivalent combinatorial reformulation (new, elementary)

For a finite support S (the shifted primes), let A be its indicator polynomial.
For V subset S, let v in F2^S. For k>=1 let d_k in F2^S be the mod-2 degree
vector of the distance-k graph on S:
   (d_k)_p = #{q in S : q = p+k or q = p-k} mod 2.
Then the AR20 cut parity condition for difference k is exactly
   <v, d_k> = 0  (mod 2).
Proof: sum_{p in V} deg_Gk(p) = cut edges + 2*internal edges = cut edges mod 2.

Moreover with E=sum_{p in V} X^p, A E^* + A^* E (Laurent) has coefficient at k
equal to <v,d_k> (k>=1), and coefficient 0 is 2*weight(V)=0, so

   AR20 cut parity for all k  <=>  A E^* = A^* E   (E^* = X^L E(1/X)).

Hence the combinatorial condition is exactly the polynomial reciprocal kernel
condition of Ar20Bridge: no relaxation. The matrix M=[d_k] (rows differences k,
columns S) gives the same kernel as G in the symmetric-kernel formulation.

## Facts discovered about this matrix

* `comb_explore.py`: among all subsets of the first 15 shifted prime positions
  (0,1,2,4,5,7,8,10,13,14,17,19,20,22,25) containing 0, 49 subsets have
  rank(d_k) < |S|-1.  They are NOT only the initial segments.  Bad subset sizes:
  3:6, 4:18, 5:6, 6:8, 7:6, 8:1, 9:1, 10:1, 11:1, 12:1 (largest size 12).
  Largest example S=(0,1,4,5,7,8,10,13,14,17,19,20),
  nullspace 2 = span{allones, v}, v supported at exponents
  (1,4,8,13,14,19) (primes 5,11,19,29,31,41).
  So no purely additive theorem "all prime subsets of size>=N are rigid".
* `comb_monotone.py`: rigidity is NOT monotone for arbitrary prime subsets:
  several rigid subsets become bad on adjoining the next shifted prime
  (e.g. {0,1}+2, {0,1,4}+5, {0,1,2,4,5,7}+8, ...).
  Initial segments being rigid is therefore not an automatic closure property.
* `bad_random_subsets.py`: random subsets of shifted primes (up to first 2000
  prime positions) of sizes 8..100: 0 bad in 200/60 trials per size.  Bad
  subsets are special.
* `row_subset.py`: for initial segments q=8..30 (q=#elements) the full row
  space is always even-subspace (rank q-1). Subsets of rows with k in S, or
  k<=q, usually but not always already span (q=9: k<=q rank 7<8; q=14,15,20,22
  failures; k<=25 fails at q=27,28,29).  No obvious small certificate set.
* m=8 bad kernel: S={0,1,2,4,5,7,8}; kernel v = {1,5,7} = primes {5,13,17}
  = primes ==1 mod4 in S, and its complement {0,2,4,8}; matches README's
  mod-4 partition.  Bad subsets include a reflection-symmetric one
  S={0,1,4,5} (A palindromic), which is bad for trivial reasons
  (H=A, any symmetric G supported in S).

## Run in progress

`rankcheck3.exe` (copy of dir1/rankcheck2.cs with Hstart argument) is running
`rankcheck3.exe 56 53` (h=53..56, N=max(56,2h)), log redirected (persistent)
to `rankcheck3_53_56.log`.  Earlier exhaustive result: all h<=52 good.
As of 16:31:53 the log has:
  h=53 Hcount=67108864 bad(dim!=1)=0 elapsed=268.9
  h=54 Hcount=134217728 bad(dim!=1)=0 elapsed=753.3
  h=55 Hcount=134217728 bad(dim!=1)=0 elapsed=1235.8
FINAL: h=56 also finished with bad=0:
  h=56 Hcount=268435456 bad(dim!=1)=0 elapsed=2117.4
  TOTAL BAD 0
So exhaustive is now through h=56: no bad H anywhere at N=max(56,2h) for
h<=56.  New layers checked: 603,979,776 H total (h=53:67,108,864;
h=54:134,217,728; h=55:134,217,728; h=56:268,435,456), 35.3 min.
Rank check used the same code as validated dir1/rankcheck2.cs except adding
the Hstart argument (verified by Compare-Object: only the 3 Hstart edits).

## More checks (negative)

* `small_k_test.py`: rows with k<=q do NOT always span for q=40..300
  (q=43,44,45,47,48,54,59,65,66,69,... many failures), so `k<=q` is not
  a clean sufficient certificate set.  (Sparse earlier sample q=50,60,80,
  100,150,200 happened to pass.)
* `palindromic_prefix.py`: initial segment reflection symmetric (A palindromic)
  iff for P=last prime, all primes q<P have P+3-q prime.  Checked primes to
  2e6: only P=3,5,7.  So no palindromic-initial-segment counterexample.
* For m=8 the kernel vector {1,5,7} in exponent coordinates corresponds to
  primes {5,13,17} = the primes ==1 mod 4 in S_8 (matches README).
