#include<bits/stdc++.h>
using namespace std;

class DSU{
    private:
    const int N=1e6;
    vector<int>par,rank,size;
    public:

    DSU(int n){
        rank.resize(n+1,0);
        size.resize(n+1);
        par.resize(n+1);
        for(int i=0;i<=n;i++){
            par[i]=i;
            size[i]=1;
        }
    }

    int findpar(int u){
        if(u==par[u]){
            return u;
        }
        return par[u]=findpar(par[u]);
    }

    void UnionbyRank(int a,int b){
        a=findpar(a);
        b=findpar(b);

        if(a==b){
            return;
        }

        if(rank[a]<rank[b]){
            par[a]=b;
        }
        else if(rank[a]>rank[b]){
            par[b]=a;
        }
        else{
            par[b]=a;
            rank[a]++;
        }
    }
    void UnionBySize(int a,int b){
        a=findpar(a);
        b=findpar(b);

        if(a==b){
            return;
        }

        if(size[a]<size[b]){
            swap(a,b);
        }

        par[b]=a;
        size[a]+=size[b];
    }
};

int main(){
    
}