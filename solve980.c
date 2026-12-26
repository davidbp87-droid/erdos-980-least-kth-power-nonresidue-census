// Erdős #980 finite census: S_k(X)=sum_{p<X, p=1 mod k} n_k(p), k=2..12
// n_k(p)=least kth-power nonresidue mod p (prime, tested via a^((p-1)/k)!=1)
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
static uint64_t powmod(uint64_t a,uint64_t e,uint64_t m){
  __uint128_t r=1,b=a%m;
  while(e){ if(e&1) r=r*b%m; b=b*b%m; e>>=1; }
  return (uint64_t)r;
}
int main(int argc,char**argv){
  long X = argc>1?atol(argv[1]):100000000L;
  char *comp=calloc(X,1);
  long *primes=malloc(sizeof(long)*(X/10+100)); long np=0;
  for(long i=2;i<X;i++) if(!comp[i]){ primes[np++]=i; if(i*i<X) for(long j=i*i;j<X;j+=i) comp[j]=1; }
  fprintf(stderr,"pi(%ld)=%ld\n",X,np);
  long small[]={2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97};
  // checkpoints
  long cps[]={1000,10000,100000,1000000,10000000,100000000};
  for(int ci=0;ci<6;ci++){
    long cp=cps[ci]; if(cp>X) break;
    for(long k=2;k<=12;k++){
      long long cnt=0,sum=0; long mx=0,argmx=0;
      long long dist[128]={0};
      for(long i=0;i<np && primes[i]<cp;i++){
        long p=primes[i]; if((p-1)%k) continue;
        long nk=-1;
        for(int t=0;t<25;t++){ long q=small[t]; if(q>=p) break;
          if(powmod(q,(p-1)/k,p)!=1){ nk=q; break; } }
        if(nk<0){ fprintf(stderr,"no small nonresidue p=%ld k=%ld\n",p,k); return 1; }
        cnt++; sum+=nk; if(nk>mx){mx=nk;argmx=p;} if(nk<128) dist[nk]++;
      }
      printf("X=%ld k=%ld count=%lld sum=%lld max=%ld argmax_p=%ld dist=",cp,k,cnt,sum,mx,argmx);
      for(long q=2;q<=mx;q++) if(dist[q]) printf("%ld:%lld,",q,dist[q]);
      printf("\n"); fflush(stdout);
    }
  }
  return 0;
}
