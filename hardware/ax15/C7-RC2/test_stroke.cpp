#include <cassert>
#include <cstdio>
#include "Learn/Stroke.h"

unsigned sampled(bool b,int line,int cell,int mod=-1){
 unsigned drive=1u<<(line+(b?8:0)),m=drive;
 for(int k=0;k<2;k++){
   int c=k?mod:cell;
   if(c>=0 && (drive & Stroke::mask(c)))m|=Stroke::mask(c);
 }
 return m^0x1ffff;
}
int main(){
 int cases=0;
 for(int dir=0;dir<2;dir++){
   bool b=dir!=0;int n=b?9:8;
   for(int k=0;k<72;k++){
     for(int mod=-1;mod<72;mod++){
       if(mod==k)continue;
       Stroke s(k,mod,b);
       for(int cycle=0;cycle<2;cycle++){
         for(int line=0;line<n;line++){
           for(int r=0;r<5;r++)assert(s.observe(sampled(b,line,k,mod)));
           assert(s.observe(0x1ffff));
         }
         assert(s.verified()==(cycle==1));
       }
       cases++;
     }
     Stroke missing(k,-1,b),stuck(k,-1,b),conflict(k,-1,b);
     for(int i=0;i<60;i++){
       assert(missing.observe(sampled(b,i%n,-1)));
       assert(stuck.observe(sampled(b,b?k%9:k/9,k)));
     }
     assert(!missing.verified()&&!stuck.verified());
     int other=(k+1)%72;
     assert(!conflict.observe(sampled(b,b?other%9:other/9,other)));
     assert(!conflict.observe((b?0x300:3)^0x1ffff));
   }
 }
 printf("%d stroke/chord cases plus missing, stuck and unexpected input checks passed\n",cases);
}
