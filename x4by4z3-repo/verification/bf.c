#include <stdio.h>
#include <stdint.h>
#include <math.h>
typedef unsigned __int128 u128;
static int B[]={5,6,17,21,33,37,41,42,57,65,66,77,78,85,91,93,101,105,113,114,137,138,141,145,149,161,165,173,177,185,197};
#define N 10000
#define M (7*9*13*19*37)
static unsigned char cub[M]; static uint32_t x4m[N+1], y4m[N+1];
static u128 x4[N+1];
static unsigned g(unsigned a,unsigned b){while(b){unsigned t=a%b;a=b;b=t;}return a;}
static int iscube(u128 n, uint64_t *r){
  long double c=cbrtl((long double)n); uint64_t z=(uint64_t)llroundl(c);
  for(int64_t d=-2; d<=2; d++){ uint64_t t=z+d; if((u128)t*t*t==n){*r=t;return 1;} }
  return 0;}
int main(){
  for(uint64_t i=0;i<M;i++) cub[(i*i%M)*i%M]=1;
  for(int i=0;i<=N;i++){ x4[i]=(u128)i*i*i*i; x4m[i]=(uint32_t)(x4[i]%M);}
  long long tot=0, sols=0, tested=0;
  for(int bi=0;bi<31;bi++){ uint64_t b=B[bi]; long long found=0;
    for(int y=1;y<=N;y++){ u128 by=b*x4[y]; uint32_t bym=(uint32_t)(by%M);
      for(int x=0;x<=N;x++){ uint32_t m=x4m[x]+bym; if(m>=M)m-=M; if(!cub[m])continue;
        if(g(x,y)!=1) continue; tested++;
        uint64_t z; if(iscube(x4[x]+by,&z)){found++; printf("SOLUTION b=%llu x=%d y=%d z=%llu\n",(unsigned long long)b,x,y,(unsigned long long)z);} } }
    printf("b=%llu nontrivial solutions with 0<=x<=%d,1<=y<=%d: %lld\n",(unsigned long long)b,N,N,found); fflush(stdout); sols+=found;}
  printf("TOTAL %lld (cube tests after filter: %lld)\n",sols,tested);
  /* self-test of iscube on a known identity: 2^4+ 2*... */
  uint64_t z; printf("selftest %d %d\n", iscube((u128)123456789ULL*123456789ULL*123456789ULL,&z), iscube((u128)123456789ULL*123456789ULL*123456789ULL+1,&z));
}
