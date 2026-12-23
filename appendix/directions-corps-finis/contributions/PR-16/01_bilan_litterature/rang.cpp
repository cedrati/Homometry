// Moteur neuf : supports minimaux, epinglages, tau, ell' pour le modele abstrait et pour A*.
// mode abstract : ./rang abstract p n kmax      (V normalise {0},{0,1},{0,1,x} ; M contient (1,0))
// mode astar    : ./rang astar p s              (A* mod p, directions de support s, une par classe projective)
#include <bits/stdc++.h>
using namespace std;
int P; int INV[64];
static inline int md(long long x){ x%=P; return x<0?x+P:x; }
struct L { int w,a; };                                   // x = a + w t ; w = 0 : passive
// instants de rencontre ; pour chaque instant, la liste des paires (indices dans le vecteur de droites)
static uint64_t Tmask(const vector<L>& ls){
    uint64_t T=0;
    for(size_t i=0;i<ls.size();i++) for(size_t j=i+1;j<ls.size();j++) if(ls[i].w!=ls[j].w)
        T|=1ULL<<md((long long)(ls[j].a-ls[i].a)*INV[md(ls[i].w-ls[j].w)]);
    return T;
}
static vector<L> arr(const vector<int>& V,const vector<L>& M){ vector<L> r; for(int v:V) r.push_back({0,v}); for(auto&m:M) r.push_back(m); return r; }
static bool isfree(const vector<int>& V,const vector<L>& M,const L& X){
    vector<L> a=arr(V,M); uint64_t T=Tmask(a); a.push_back(X); return Tmask(a)==T;
}
struct Res { int r, ell, tau, Qn; bool ok; };
// support minimal (le premier trouve par taille croissante) + structure d'epinglage
static Res analyse(const vector<int>& V,const vector<L>& M,const L& X){
    int k=M.size(); vector<L> best; bool found=false;
    for(int s=0;s<=k && !found;s++){
        vector<int> idx(s); iota(idx.begin(),idx.end(),0);
        while(true){
            vector<L> S; for(int i:idx) S.push_back(M[i]);
            if(isfree(V,S,X)){ best=S; found=true; break; }
            int j=s-1; while(j>=0 && idx[j]==k-s+j) j--; if(j<0) break; idx[j]++; for(int t=j+1;t<s;t++) idx[t]=idx[t-1]+1;
        }
    }
    Res R{(int)best.size(),0,0,0,true};
    int n=V.size(), r=best.size(); vector<L> a=arr(V,best); int na=a.size();
    // paires par instant
    map<int,vector<pair<int,int>>> ev;
    for(int i=0;i<na;i++) for(int j=i+1;j<na;j++) if(a[i].w!=a[j].w)
        ev[md((long long)(a[j].a-a[i].a)*INV[md(a[i].w-a[j].w)])].push_back({i,j});
    R.ell=(int)ev.size()-n;
    // epinglages (actifs = indices n..na-1)
    vector<int> pinCount; map<int,vector<int>> pins;
    for(auto& e:ev){ vector<int> who; for(int y=n;y<na;y++){ bool all=true; for(auto&pr:e.second) if(pr.first!=y && pr.second!=y){all=false;break;} if(all) who.push_back(y);} if(!who.empty()) pins[e.first]=who; }
    set<int> A1; vector<pair<int,int>> edges;
    for(auto& pq:pins){ if(pq.second.size()==1) A1.insert(pq.second[0]); else edges.push_back({pq.second[0],pq.second[1]}); }
    R.Qn=edges.size();
    vector<int> par(na); iota(par.begin(),par.end(),0);
    function<int(int)> f=[&](int x){ return par[x]==x?x:par[x]=f(par[x]); };
    for(auto&e:edges) par[f(e.first)]=f(e.second);
    map<int,vector<int>> comp; for(int y=n;y<na;y++) comp[f(y)].push_back(y);
    for(auto&c:comp){ if(c.second.size()<2) continue; int e=0; for(auto&ed:edges) if(f(ed.first)==c.first) e++;
        bool allA2=true; for(int y:c.second) if(A1.count(y)) allA2=false;
        if(allA2 && e==(int)c.second.size()-1) R.tau++; }
    R.ok = (R.r <= R.ell+1);
    return R;
}
int main(int argc,char**argv){
    string mode=argv[1]; P=atoi(argv[2]);
    for(int x=1;x<P;x++) for(int y=1;y<P;y++) if(x*y%P==1) INV[x]=y;
    map<string,long long> stat; long long worstgap=-99; string worst;
    if(mode=="abstract"){
        int n=atoi(argv[3]), kmax=atoi(argv[4]);
        vector<vector<int>> Vs; if(n==1) Vs={{0}}; else if(n==2) Vs={{0,1}}; else for(int x=2;x<P;x++) Vs.push_back({0,1,x});
        vector<L> pts; for(int w=1;w<P;w++) for(int a=0;a<P;a++) pts.push_back({w,a});
        vector<L> others; for(auto&q:pts) if(!(q.w==1&&q.a==0)) others.push_back(q);
        for(auto& V:Vs) for(int k=1;k<=kmax;k++){
            int m=k-1; int N=others.size(); vector<int> idx(m); iota(idx.begin(),idx.end(),0);
            while(true){
                vector<L> M={{1,0}}; for(int i:idx) M.push_back(others[i]);
                uint64_t T=Tmask(arr(V,M)); int Tc=__builtin_popcountll(T);
                if(T && Tc<=P-2){
                    for(auto&X:pts){ bool in=false; for(auto&m:M) if(m.w==X.w&&m.a==X.a) in=true; if(in) continue;
                        vector<L> a=arr(V,M); a.push_back(X); if(Tmask(a)!=T) continue;
                        Res R=analyse(V,M,X); if(R.r==0) continue;
                        stat["supports"]++; stat["tau="+to_string(R.tau)]++;
                        long long g=R.r-(R.ell+1);
                        if(R.tau>=2){ stat["tau>=2"]++; if(g>worstgap){ worstgap=g; ostringstream o; o<<"V="; for(int v:V)o<<v<<" "; o<<"M="; for(auto&q:M)o<<"("<<q.w<<","<<q.a<<")"; o<<" X=("<<X.w<<","<<X.a<<") r="<<R.r<<" ell'="<<R.ell; worst=o.str(); } }
                        if(!R.ok){ stat["VIOLATION"]++; }
                        stat["r="+to_string(R.r)]++;
                    }
                }
                if(m==0) break; int j=m-1; while(j>=0 && idx[j]==N-m+j) j--; if(j<0) break; idx[j]++; for(int t=j+1;t<m;t++) idx[t]=idx[t-1]+1;
            }
        }
    } else {
        int s=atoi(argv[3]); const long long AS[7]={0,1,15,36,66,70,91};
        // statistiques par classe projective : actifs libres (au sens : retirer l'actif ne change pas T), rangs
        for(int mask=1;mask<128;mask++){ if(__builtin_popcount(mask)!=s) continue;
            vector<int> idx; for(int i=0;i<7;i++) if(mask>>i&1) idx.push_back(i);
            vector<int> cnt(s,1); bool done=false;
            while(!done){
                int w[7]={0}; for(int j=0;j<s;j++) w[idx[j]]=cnt[j];
                set<int> Vs; set<pair<int,int>> Ms;
                for(int i=0;i<7;i++){ int a=AS[i]%P; if(w[i]==0) Vs.insert(a); else Ms.insert({w[i],a}); }
                vector<int> V(Vs.begin(),Vs.end()); vector<L> M; for(auto&q:Ms) M.push_back({q.first,q.second});
                uint64_t T=Tmask(arr(V,M)); int Tc=__builtin_popcountll(T);
                stat["classes"]++;
                int nfree=0, rmax=0;
                for(size_t x=0;x<M.size();x++){
                    vector<L> rest; for(size_t y=0;y<M.size();y++) if(y!=x) rest.push_back(M[y]);
                    if(Tmask(arr(V,rest))!=T) continue;
                    nfree++; Res R=analyse(V,rest,M[x]);
                    rmax=max(rmax,R.r); stat["actif libre, r="+to_string(R.r)]++; stat["actif libre, tau="+to_string(R.tau)]++;
                    if(!R.ok) stat["VIOLATION r>ell'+1"]++;
                    if(V.size()>=1 && R.r>=1 && R.r==R.ell+1) stat["egalite r=ell'+1"]++;
                }
                stat["classes avec "+to_string(nfree)+" actif(s) libre(s)"]++;
                // lien avec |T| : niveau moyen des classes avec / sans actif libre
                stat[string(nfree?"avec libre":"sans libre")+" : somme |T|"]+=Tc;
                stat[string(nfree?"avec libre":"sans libre")+" : nb"]++;
                { char b[64]; snprintf(b,64,"|T|=%02d : classes",Tc); stat[b]++; if(nfree){ snprintf(b,64,"|T|=%02d : avec libre",Tc); stat[b]++; } }
                int j=1; while(j<s && cnt[j]==P-1){cnt[j]=1;j++;} if(j>=s) done=true; else cnt[j]++;
            }
        }
    }
    for(auto&kv:stat) printf("%s : %lld\n",kv.first.c_str(),kv.second);
    if(!worst.empty()) printf("pire ecart r-(ell'+1) parmi tau>=2 : %lld ; %s\n",worstgap,worst.c_str());
}
