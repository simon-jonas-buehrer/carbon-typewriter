#pragma once
#include "Matrix.h"
// Active-low. The decoder selects one line from the commissioned scan bank.
// A switch closure is not evidence of a mechanical print.
struct Stroke {
  int target, modifier;
  bool scanB;
  unsigned visits=0, modVisits=0, swept=0;
  int last=-1;
  Stroke(int t,int m,bool b):target(t),modifier(m),scanB(b){}
  static unsigned mask(int c){return (1u<<(c/9)) | (1u<<(8+c%9));}
  bool observe(unsigned levels){
    unsigned m=levels^0x1ffffu;
    if(!m)return true;
    unsigned scan=scanB?m>>8:m&255;
    if(!scan || (scan&(scan-1)))return false;
    int line=__builtin_ctz(scan);
    swept|=scan;
    unsigned expected=scanB?scan<<8:scan;
    if(mask(target)&expected)expected|=mask(target);
    if(modifier>=0 && (mask(modifier)&(scanB?scan<<8:scan)))expected|=mask(modifier);
    if(m!=(scanB?scan<<8:scan) && m!=expected)return false;
    if(m==expected && last!=line){
      if((m&mask(target))==mask(target))visits++;
      if(modifier>=0 && (m&mask(modifier))==mask(modifier))modVisits++;
    }
    last=line;
    return true;
  }
  bool verified()const{
    return swept==(scanB?511u:255u) && visits>=2 && (modifier<0 || modVisits>=2);
  }
};
