#include <algorithm>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <iostream>
#include <iomanip>
#include <vector>
#include <limits>
#include <string>
using ld=long double;
struct Line {ld a,d,start; int64_t p,t;};
struct Stream {
 int64_t t=0,N; bool positive; ld b,alpha; Line line; bool done=false;
 Stream(int64_t N_,bool pos,ld b_):N(N_),positive(pos),b(b_),alpha(b_/(b_+2)){next();}
 void next(){
  while(++t<=N){
   ld at=alpha*t; int64_t p=positive?(int64_t)floorl(at):(int64_t)ceill(at);
   if(p<1)continue;
   ld sig=b*t-(b+2)*p;
   if(positive && !(sig>=0 && sig<=b))continue;
   if(!positive && !(sig<0 && sig>=-(b+2)))continue;
   ld m=p+(b+2)*t;
   ld s=std::max(-sig,ld(0));
   line={positive?2*ld(p):b*(t-p),-p-p*m+s*(p+t),0,p,t};return;
  }done=true;
 }
};
int main(int argc,char**argv){
 int64_t N=argc>1?atoll(argv[1]):2000000;
 ld b=(argc>2 && std::string(argv[2])=="phi")?(1+sqrtl(5))/2:sqrtl(2);
 ld D=(b+1)*(b+4);
 std::vector<Line> hull;hull.reserve(100000);hull.push_back({0,0,-INFINITY,0,0});
 Stream pos(N,true,b), neg(N,false,b);
 auto insert=[&](Line line){
  while(!hull.empty()){
   if(line.a==hull.back().a){if(line.d<=hull.back().d)return;hull.pop_back();continue;}
   ld z=(hull.back().d-line.d)/(line.a-hull.back().a);
   if(z<=hull.back().start){hull.pop_back();continue;}
   line.start=z;break;
  }
  if(hull.empty())line.start=-INFINITY;
  hull.push_back(line);
 };
 while(!pos.done||!neg.done){
  if(neg.done||(!pos.done&&pos.line.a<=neg.line.a)){insert(pos.line);pos.next();}
  else{insert(neg.line);neg.next();}
 }
 std::vector<int64_t> cuts;
 for(ld v=100;v<=N;v*=powl(2,ld(1)/4))cuts.push_back((int64_t)llroundl(v));
 for(int64_t v:{100LL,1000LL,4000LL,10000LL}){ld x=v;while(x<=N){cuts.push_back((int64_t)llroundl(x));x*=powl(1+sqrtl(2),3);}}
 cuts.push_back(N);std::sort(cuts.begin(),cuts.end());cuts.erase(std::unique(cuts.begin(),cuts.end()),cuts.end());
 std::vector<ld> levels;for(int j=0;j<=40;++j)levels.push_back(j*.025L);
 std::vector<int64_t> cdfs(levels.size(),0);
 size_t hi=0,ci=0;ld sum=0,sum2=0;int64_t bad=0;ld maxerr=0;
 std::cout<<std::setprecision(17)<<"{\"N\":"<<N<<",\"b\":"<<(double)b<<",\"hull_size\":"<<hull.size()<<",\"cdf_levels\":[";
 for(size_t j=0;j<levels.size();++j)std::cout<<(j?",":"")<<(double)levels[j];std::cout<<"],\"prefixes\":[";bool first=true;
 for(int64_t n=2;n<=N;++n){
  while(hi+1<hull.size()&&hull[hi+1].start<=n)++hi;
  auto l=hull[hi];ld c=n-.5L;ld Q;
  if(l.p==0)Q=b*c*c;
  else{
   ld m=l.p+(b+2)*l.t,e=c-m,sig=b*l.t-(b+2)*l.p;
   if(sig>=0)Q=b*e*e+(b+2)*sig*(c+e);
   else{ld s=-sig;Q=b*e*e+b*s*e+b*(b+2)*s*c+D*s/2-(b+1)*s*s;}
   if(l.p+l.t>n)++bad;
  }
  if(n<=1000){ld best=b*c*c;for(int64_t t=1;t<n;++t){ld at=b/(b+2)*t;for(int64_t p=std::max<int64_t>(1,floorl(at));p<=ceill(at);++p){ld sig=b*t-(b+2)*p;if(p+t>n||sig<-(b+2)||sig>b)continue;ld m=p+(b+2)*t,e=c-m,s=-std::min(sig,ld(0));ld q=sig>=0?b*e*e+(b+2)*sig*(c+e):b*e*e+b*s*e+b*(b+2)*s*c+D*s/2-(b+1)*s*s;best=std::min(best,q);}} maxerr=std::max(maxerr,fabsl(best-Q));}
  ld y=Q/D/powl(ld(n),ld(2)/3);sum+=y;sum2+=y*y;
  auto it=std::lower_bound(levels.begin(),levels.end(),y);for(size_t j=it-levels.begin();j<levels.size();++j)++cdfs[j];
  if(ci<cuts.size()&&n==cuts[ci]){
   std::cout<<(first?"":",")<<"{\"N\":"<<n<<",\"mean\":"<<(double)(sum/(n-1))<<",\"mean2\":"<<(double)(sum2/(n-1))<<",\"cdf_counts\":[";
   for(size_t j=0;j<cdfs.size();++j)std::cout<<(j?",":"")<<cdfs[j];std::cout<<"]}";first=false;++ci;
  }
 }
 std::cout<<"],\"infeasible_selected\":"<<bad<<",\"brute_force_max_error_through_1000\":"<<(double)maxerr<<"}\n";
}
