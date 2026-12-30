// Two-layer A* router. Units are tenths of a millimetre.
#include <iostream>
#include <vector>
#include <cmath>
#include <queue>
#include <algorithm>
using namespace std;
constexpr int W=771,H=701,L=W*H,N=L*2;
struct Box {int n,z;double x,y,w,h;bool hole;};
vector<Box> boxes;
int cost[N],pred[N];
bool blocked[N],viaBlock[L];
int at(int x,int y,int z){return x+y*W+z*L;}
int X(int p){return p%W;}
int Y(int p){return (p%L)/W;}
void mark(Box b,int net,double rad){
 int x1=max(0,int(b.x-b.w-10)),x2=min(W-1,int(b.x+b.w+10));
 int y1=max(0,int(b.y-b.h-10)),y2=min(H-1,int(b.y+b.h+10));
 for(int y=y1;y<=y2;y++)for(int x=x1;x<=x2;x++){
  double dx=max(0.,abs(b.x-x)-b.w),dy=max(0.,abs(b.y-y)-b.h);
  double dist=sqrt(dx*dx+dy*dy);
  if(b.hole && dist<3.6)viaBlock[at(x,y,0)]=true;
  if(b.n==net)continue;
  if(dist<5)viaBlock[at(x,y,0)]=true;
  if(dist<rad+2)for(int z=0;z<2;z++)if(z==b.z||b.z==2)blocked[at(x,y,z)]=true;
 }
}
void route(int net,int a,int b,int width,int iso){
 fill(cost,cost+N,100000000);
 fill(blocked,blocked+N,false);fill(viaBlock,viaBlock+L,false);
 for(auto r:boxes)mark(r,net,width*.5);
 priority_queue<pair<int,int>> q;
 auto push=[&](int p,int s,int c){
  if(cost[p]<=c||blocked[p])return;
  cost[p]=c;pred[p]=s;
  int dx=abs(X(p)-X(b)),dy=abs(Y(p)-Y(b));
  q.push({-c-10*max(dx,dy)-4*min(dx,dy),p});
 };
 push(a,-1,0);
 while(!q.empty()){
  auto p=q.top().second;q.pop();
  if(p==b)break;
  for(int dx=-1;dx<=1;dx++)for(int dy=-1;dy<=1;dy++){
   int x=X(p)+dx,y=Y(p)+dy;
   if(x<7||x>763||y<7||y>693)continue;
   int d=dx+dy*W;
   if(d)push(p+d,p,cost[p]+(dx*dy?14:10)+(pred[p]>=0&&p-pred[p]!=d?26:0)+(p>=L?1:0));
   else if(!viaBlock[p%L])push(p>=L?p-L:p+L,p,cost[p]+(iso?450:atoi(getenv("PEN")?getenv("PEN"):"210")));
  }
 }
 if(cost[b]>=100000000){cerr<<"failed "<<net<<" "<<X(a)<<","<<Y(a)<<" -> "<<X(b)<<","<<Y(b)<<endl;return;}
 int last=b;
 for(int p=b;p!=a;){
  int r=pred[p];bool v=p/L!=r/L;
  double h=v?3:width*.5;
  boxes.push_back({net,v?2:p/L,double(X(p)),double(Y(p)),h,h,v});
  if(r==a||p-r!=r-pred[r]){
   cout<<net<<" "<<X(last)<<" "<<Y(last)<<" "<<last/L<<" "<<X(r)<<" "<<Y(r)<<" "<<r/L<<" "<<width<<"\n";
   last=r;
  }
  p=r;
 }
}
int main(){
 int n,z,h;double x,y,w,d;
 while(cin>>n&&n>=0){
  cin>>z>>x>>y>>w>>d>>h;boxes.push_back({n,z,x,y,w,d,bool(h)});
 }
 int a,b,c,e,i;
 while(cin>>n>>a>>b>>c>>e>>w>>i)route(n,at(a,b,0),at(c,e,0),w,i);
}
