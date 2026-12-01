#include <stdio.h>
#include <math.h>
typedef unsigned __int128 u128;
long g(long a,long b){while(b){long t=a%b;a=b;b=t;}return a;}
int main(){ for(long b=2;b<=200;b++) for(long x=0;x<=3000;x++) for(long y=1;y<=3000;y++){ if(g(x,y)!=1) continue;
 u128 n=(u128)x*x*x*x+(u128)b*y*y*y*y; long double c=cbrtl((long double)n); long z=(long)(c+0.5);
 for(long t=z-1;t<=z+1;t++) if((u128)t*t*t==n) printf("%ld %ld %ld %ld\n",b,x,y,t);} }
