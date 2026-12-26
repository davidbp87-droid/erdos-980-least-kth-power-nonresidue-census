# Adversarial self-audit (no independent reviewer available; same agent)

- Criterion: for p=1 mod k, a is a k-th power residue iff a^((p-1)/k)=1.
  This uses gcd(k,p-1)=k, true exactly under p=1 mod k; primes not
  1 mod k are excluded, matching the problem statement's sum.
- Least nonresidue is prime: if composite a were least, a prime factor
  q<a would also be a nonresidue (residues are multiplicatively closed).
  Candidate list extends to 97; the scan aborts if none works (never
  happened; max observed 67 at k=2).
- Independent verification covers X<=10^6 fully in Python and brute-force
  residue sets for p<200; X=10^7,10^8 rows are checked only for internal
  consistency (distribution sums) plus the same C code path. A sieve bug
  affecting only large p would not be caught by verify.py; pi(10^8)=
  5761455 printed by the solver matches the known value, and counts for
  k=3 and k=6 agree as they must (p=1 mod 6 iff p=1 mod 3 for p>3).
- Novelty is a dated-search statement (2026-12-26), not priority proof.
  OEIS A053760 b-file reaches only the 10,000th prime; general-k sums
  may exist in literature not located. Problem is proved (Erdos k=2,
  Elliott general); nothing here is a solution or prize claim.
