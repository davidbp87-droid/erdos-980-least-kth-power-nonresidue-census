#!/usr/bin/env python3
"""Independent verification for Erdős #980 census (stdlib only).
1) Brute-force residue sets for small p,k vs powmod criterion.
2) Independent Python sieve recomputation of all rows with X<=10^6.
3) Internal consistency of every shipped row (dist sums to count/sum).
4) Negative controls that must fail."""
import re, sys
def primes_upto(n):
    comp=bytearray(n); ps=[]
    for i in range(2,n):
        if not comp[i]:
            ps.append(i)
            if i*i<n:
                comp[i*i:n:i]=b"\x01"*(((n-1-i*i)//i)+1)
    return ps
SMALL=[2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97]
def nk(p,k):
    for q in SMALL:
        if pow(q,(p-1)//k,p)!=1: return q
    raise AssertionError((p,k))
# 1) brute force
for p in primes_upto(200):
    for k in range(2,13):
        if (p-1)%k: continue
        residues={pow(a,k,p) for a in range(1,p)}
        brute=next(a for a in range(2,p) if a not in residues)
        assert brute==nk(p,k),(p,k,brute,nk(p,k))
print("brute-force residue-set check p<200, k=2..12: OK")
# parse shipped results
rows={}
for line in open("results980.txt"):
    m=re.match(r"X=(\d+) k=(\d+) count=(\d+) sum=(\d+) max=(\d+) argmax_p=(\d+) dist=(.*)",line.strip())
    if not m: continue
    X,k,cnt,s,mx,am,dist=m.groups()
    d=dict((int(a),int(b)) for a,b in re.findall(r"(\d+):(\d+)",dist))
    rows[(int(X),int(k))]=(int(cnt),int(s),int(mx),int(am),d)
    # 3) consistency
    assert sum(d.values())==int(cnt),line
    assert sum(q*v for q,v in d.items())==int(s),line
    assert max(d)==int(mx),line
print(f"internal consistency of {len(rows)} shipped rows: OK")
# 2) independent recomputation X<=1e6
ps=primes_upto(10**6)
for X in [1000,10000,100000,1000000]:
    for k in range(2,13):
        vals=[(p,nk(p,k)) for p in ps if p<X and (p-1)%k==0]
        cnt=len(vals); s=sum(v for _,v in vals); mx=max(v for _,v in vals)
        am=next(p for p,v in vals if v==mx)
        d={}
        for _,v in vals: d[v]=d.get(v,0)+1
        assert rows[(X,k)]==(cnt,s,mx,am,d),(X,k,rows[(X,k)],(cnt,s,mx,am,d))
print("independent Python recomputation X<=10^6, k=2..12: OK")
# 4) negative controls
assert nk(7,2)==3 and nk(7,2)!=2
assert rows[(1000000,2)][1]!=286212  # perturbed sum must not match
assert all(q in SMALL for (_,_),(_,_,_,_,d) in rows.items() for q in d)  # least nonresidue is prime
print("negative controls: OK")
print("ALL CHECKS PASSED")
