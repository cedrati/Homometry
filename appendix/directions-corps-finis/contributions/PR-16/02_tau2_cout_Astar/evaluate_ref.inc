template <typename T>
static vector<int> canonicalize(const vector<T>& keys) {
    unordered_map<T, int> seen; seen.reserve(keys.size()*2);
    vector<int> result(keys.size()); int next_label=0;
    for (size_t i=0;i<keys.size();++i){
        auto it=seen.find(keys[i]);
        if(it==seen.end()){seen.emplace(keys[i],next_label);result[i]=next_label;++next_label;}
        else result[i]=it->second;
    }
    return result;
}
static vector<int> fiberSizes(const vector<int>& rgs){ int m=0; for(int x:rgs) m=max(m,x); vector<int> s(m+1,0); for(int x:rgs) s[x]++; return s; }
static long long costFromSizes(const vector<int>& s){ long long L=0; for(int x:s) L+=(long long)x*(x-1)/2; return L; }
struct Result { vector<long long> spectrum; int horizon=-1; long long cost=0; int numInitialFibers=0; vector<int> initialFiberSizes; };
static Result evaluate(const array<long long,7>& A, const array<long long,7>& w, int p, int maxSteps) {
    Result res; vector<long long> obsKey(p);
    for (int t=0;t<p;++t){
        vector<long long> vals(7);
        for(int i=0;i<7;++i){ long long v=(A[i]+(long long)t*w[i])%p; if(v<0)v+=p; vals[i]=v; }
        vector<int> rgs=canonicalize(vals); long long packed=0; for(int d:rgs) packed=packed*7+d; obsKey[t]=packed;
    }
    vector<int> P=canonicalize(obsKey);
    { vector<int> s0=fiberSizes(P); res.numInitialFibers=(int)s0.size(); res.initialFiberSizes=s0; sort(res.initialFiberSizes.rbegin(),res.initialFiberSizes.rend()); }
    long long cost=0;
    for(int k=0;k<=maxSteps;++k){
        vector<int> sizes=fiberSizes(P); long long L=costFromSizes(sizes); res.spectrum.push_back(L);
        if(L==0){res.horizon=k;break;}
        cost+=L; vector<long long> sig(p);
        for(int t=0;t<p;++t) sig[t]=(long long)P[t]*p+P[(t+1)%p];
        P=canonicalize(sig);
    }
    res.cost=cost; return res;
}

