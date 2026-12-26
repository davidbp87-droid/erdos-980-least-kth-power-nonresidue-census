# Erdős #980 — exact census of least k-th power nonresidues, k=2..12, p<10^8

Finite computational partial result for Erdős problem #980: for k≥2 let
n_k(p) be the least positive integer that is not a k-th power residue
modulo the prime p; is Σ_{p<x, p≡1 mod k} n_k(p) ~ c_k·x/log x for some
c_k>0? (Yes: Erdős for k=2, Elliott in general — the problem is proved.)
This package does **not** solve the problem and claims no prize; it gives
the exact finite sums, counts, means, distributions and maxima.

## Results (exact)

Checkpoints X=10^3,…,10^8 for every k=2..12 are in `results980.txt`
(count, sum, max, first prime attaining the max, full distribution of
n_k(p) values). Headline rows at X=10^8:

| k | #{p<10^8, p≡1 mod k} | Σ n_k(p) | mean | max n_k(p) | first p |
|---|---|---|---|---|---|
| 2 | 5,761,454 | 21,148,246 | 3.670644 | 67 | 48,473,881 |
| 3 | 2,880,517 | 7,755,850 | 2.692520 | 41 | 65,139,031 |
| 4 | 2,880,504 | 6,980,265 | 2.423279 | 31 | 25,433,521 |
| 5 | 1,440,298 | 3,316,192 | 2.302435 | 19 | 3,395,921 |
| 6 | 2,880,517 | 6,433,902 | 2.233593 | 19 | 38,702,689 |
| 7 | 960,023 | 2,103,667 | 2.191267 | 17 | 32,353,609 |
| 8 | 1,439,970 | 3,343,187 | 2.321706 | 17 | 24,415,609 |
| 9 | 959,959 | 2,053,465 | 2.139117 | 17 | 2,205,883 |
| 10 | 1,440,298 | 3,059,188 | 2.123997 | 17 | 71,554,391 |
| 11 | 576,103 | 1,214,835 | 2.108711 | 13 | 21,587,171 |
| 12 | 1,440,021 | 3,042,576 | 2.112869 | 13 | 25,396,561 |

For k=2, Σ·log(10^8)/10^8 = 3.895651, to be compared with the Erdős
constant c_2 (OEIS A098990 is the associated limiting mean constant for
the least quadratic nonresidue, OEIS A053760).

Novelty (dated searches 2026-12-26, not a priority proof): OEIS A053760
(least quadratic nonresidue) has a b-file/table only to the 10,000th
prime (T. D. Noe, per OEIS Links); no table of Σ_{p<x} n_k(p) for general
k to 10^8 was located in OEIS b-files/Links, Zenodo/DataCite, or
erdosproblemaday, and no December-2026 claim for this census was located.
December-2026 work on large least quadratic nonresidues in general exists
and is not claimed here. The problem itself is proved, not open.

## Method

`solve980.c` (C, sieve to X; run with `nice -n 10 ./solve980 100000000`).
n_k(p) is prime (a composite least nonresidue would have a smaller prime
factor that is also a nonresidue), and for p≡1 mod k, a is a k-th power
residue iff a^((p-1)/k)≡1 mod p; candidates 2,3,5,… are tested in order.

## Verification

`python3 verify.py` (stdlib): brute-force residue sets for p<200,
k=2..12; independent Python recomputation of every row with X≤10^6;
internal consistency (distribution sums to count and to Σ) of all 66
shipped rows including X=10^8; negative controls. See ADVERSARIAL.md.

## Authorship and disclosure

- Submitted by: David Balsa <davidbp87@gmail.com>
- Consent to publish: yes.
- AI disclosure: this work was carried out with Muse (Meta) Spark 1.3.
  David Balsa authorized the work and did not personally check the mathematics.
- Peer review: none. This is an unrefereed computational partial result;
  it does not claim a complete solution of the problem or any prize.

Repository (intended; creation blocked by GitHub anti-burst on
2026-12-26, package local at writing): https://github.com/davidbp87-droid/erdos-980-least-kth-power-nonresidue-census
