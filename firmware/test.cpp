#include "Learn/Matrix.h"
#include <cassert>
#include <cstdio>
uint32_t encode(uint32_t levels) {
  uint32_t raw=0xaa0000;
  for (int i=0;i<17;i++) raw|=((levels>>physical[i])&1)<<i;
  return raw;
}
int main(){
  for (int i=0;i<131072;i++)assert(unpack(encode(i))==unsigned(i));
  for(int polarity=0;polarity<2;polarity++)for(int dir=0;dir<2;dir++)for(int k=0;k<72;k++){
    Matrix m;
    int events=0;
    for(int i=0;i<1200;i++){
      int line=dir?8+(i/2)%9:(i/2)%8;
      unsigned on=1u<<line;
      if((i>=400&&i<600)||(i>=800&&i<1000)){
        if(line==(dir?8+k%9:k/9)) on|=1u<<(dir?k/9:8+k%9);
      }
      int e=m.sample(encode(polarity?on:~on),i,polarity);
      if(e>=0){assert(e==k&&m.ready(i));events++;}
    }
    assert(events==2&&m.count==0);
    assert(m.sample(0,1200)==-1&&!m.ready(1200));
    for(int i=1201;i<1600;i++) assert(m.sample(encode(~0x103),i)==-1);
    assert(closure(k)==((k/9)|((k%9==8)?384:((k%9)<<4))));
  }
  puts("All 131072 input masks and 288 scan scenarios passed");
}
