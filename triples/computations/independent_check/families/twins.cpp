// Generate all homometric non-congruent pairs (A,B) with min 0, max D <= Dmax,
// compute remaining triple types after cancelling common ones; print those with 4<=m<=6.
#include <bits/stdc++.h>
using namespace std;
int main(int argc,char**argv){
  int Dmax=atoi(argv[1]);
  long long npairs=0; map<int,long long> cntm;
  for(int D=2; D<=Dmax; D++){
    unordered_map<string, vector<unsigned>> H; H.reserve(1<<21);
    unsigned NM=1u<<(D-1);
    for(unsigned msk=0; msk<NM; msk++){
      int pts[64]; int k=0; pts[k++]=0; for(int i=1;i<D;i++) if(msk>>(i-1)&1) pts[k++]=i; pts[k++]=D;
      string h(D+1,'\0'); for(int i=0;i<k;i++) for(int j=i+1;j<k;j++) h[pts[j]-pts[i]]++;
      h.push_back((char)k);
      H[h].push_back(msk);
    }
    for(auto&kv:H){ auto&v=kv.second; if(v.size()<2) continue;
      for(size_t x=0;x<v.size();x++) for(size_t y=x+1;y<v.size();y++){
        unsigned a=v[x], b=v[y];
        // reflection of a
        unsigned ra=0; for(int i=1;i<D;i++) if(a>>(i-1)&1) ra|=1u<<((D-i)-1);
        if(ra==b) continue;
        // canonical: only count pair once modulo reflection of both: require a<=min(ra), and b vs rb
        unsigned rb=0; for(int i=1;i<D;i++) if(b>>(i-1)&1) rb|=1u<<((D-i)-1);
        // pair {a,b} ~ {ra,rb}; keep if (min(a,b),max) <= (min(ra,rb),max)
        pair<unsigned,unsigned> p1={min(a,b),max(a,b)}, p2={min(ra,rb),max(ra,rb)};
        if(p2<p1) continue;
        auto pts=[&](unsigned s){ vector<int> P; P.push_back(0); for(int i=1;i<D;i++) if(s>>(i-1)&1) P.push_back(i); P.push_back(D); return P; };
        vector<int> PA=pts(a), PB=pts(b);
        auto types=[&](vector<int>&P){ map<pair<int,int>,int> t; int k=P.size(); for(int i=0;i<k;i++) for(int j=i+1;j<k;j++) for(int l=j+1;l<k;l++){ int p=P[j]-P[i], q=P[l]-P[j]; if(p<q) swap(p,q); t[{p,q}]++; } return t; };
        auto TA=types(PA), TB=types(PB);
        vector<pair<int,int>> RA,RB;
        for(auto&e:TA){ int c=e.second - (TB.count(e.first)?TB[e.first]:0); for(int i=0;i<c;i++) RA.push_back(e.first); }
        for(auto&e:TB){ int c=e.second - (TA.count(e.first)?TA[e.first]:0); for(int i=0;i<c;i++) RB.push_back(e.first); }
        npairs++; int mm=RA.size(); if(RB.size()!=RA.size()){ printf("UNEQUAL m\n"); }
        cntm[mm]++;
        if(mm>=4 && mm<=6){ printf("%d %d %zu |",mm,D,PA.size()); for(int z:PA) printf(" %d",z); printf(" |"); for(int z:PB) printf(" %d",z); printf(" |");
          for(auto&t:RA) printf(" %d %d",t.first,t.second); printf(" |"); for(auto&t:RB) printf(" %d %d",t.first,t.second); printf("\n"); }
      }
    }
    fprintf(stderr,"D=%d done pairs so far %lld\n",D,npairs);
  }
  fprintf(stderr,"total pairs %lld\n",npairs); for(auto&e:cntm) fprintf(stderr," m=%d : %lld\n",e.first,e.second);
}
