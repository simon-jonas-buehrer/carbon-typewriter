#pragma once
#include <stdint.h>

// Serial order from QH of U12, then U11, then U10. Inputs A..H occupy bits 0..7.
constexpr uint8_t physical[17]={7,6,5,4,0,1,2,3,15,14,13,12,8,9,10,11,16};
inline uint32_t unpack(uint32_t raw) {
  uint32_t mask=0;
  for (int bit=0;bit<17;++bit) mask|=((raw>>bit)&1u)<<physical[bit];
  return mask;
}
inline uint16_t closure(int cell) {
  int b=cell%9;
  return (cell/9) | (b==8 ? 0x180 : b<<4);
}
struct Matrix {
  // A contact must be seen on distinct scan visits. Multiple bits in either
  // bank are ambiguous. Never infer a key from a whole missing bank.
  uint32_t last[72]={},released[72]={},seen[17]={};
  uint8_t hits[72]={};
  bool held[72]={}, up[72]={};
  uint32_t activity=0, fault=0;
  bool valid=false;
  int count=0;
  int sample(uint32_t word, uint32_t now, bool positive=false) {
    if ((word&0xfe0000u)!=0xaa0000u) {
      valid=false; fault=activity=now;
      for(int i=0;i<72;i++) {hits[i]=0;up[i]=false;}
      return -1;
    }
    valid=true;
    uint32_t m=unpack(word)^(positive?0:0x1ffff);
    unsigned a=m&255,b=m>>8;
    int cell=-1;
    if(a && b) {
      activity=now;
      if(!(a&(a-1)) && !(b&(b-1))) cell=__builtin_ctz(a)*9+__builtin_ctz(b);
    } else if (m && !(m&(m-1))) seen[__builtin_ctz(m)]=now;
    int event=-1;
    for(int i=0;i<72;i++){
      if(i==cell){
        if(!hits[i] || now-last[i]>65) hits[i]=1;
        else if(up[i] && now-last[i]>=2 && hits[i]<3) hits[i]++;
        last[i]=now;
        up[i]=false;
        if(hits[i]>=2 && !held[i] && now-released[i]>25) {
          held[i]=true;count++;event=i;
        }
      } else if(!a || !b) {
        up[i]=true;
        if(held[i] && now-last[i]>55) {
          held[i]=false;count--;released[i]=now;hits[i]=0;
        }
      }
    }
    return event;
  }
  bool ready(uint32_t now) const {
    if(!valid || now-fault<300) return false;
    int na=0,nb=0;
    for(int i=0;i<17;i++) if(seen[i] && now-seen[i]<200) (i<8?na:nb)++;
    return na>=4 || nb>=4;
  }
};
