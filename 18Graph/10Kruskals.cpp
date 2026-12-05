#include<bits/stdc++.h>
using namespace std;

bool comp(vector<int>a,vector<int>b){
    if(a[2]==b[2]){
        if(a[0]==b[0]){
            return a[1]<b[1];
        }
        else{
            return a[0]<b[0];
        }
    }
    else{
        return a[2]<b[2];
    }
}

class DSU{
    vector<int>par,size;
    public:
    DSU(int n){
        par.resize(n+1);
        size.resize(n+1);
        for(int i=0;i<n;i++){
            par[i]=i;
            size[i]=1;
        }
    }

    int findpar(int u){
        if(u==par[u]){
            return u;
        }
        //path compression
        return par[u]=findpar(par[u]);
    }
    
    void Union(int a,int b){
        a=findpar(a);
        b=findpar(b);
        if(a!=b){
            if(size[a]<size[b]){
                swap(a,b);
            }
            par[b]=a;
            size[a]+=size[b];
        }
    }
};

int main(){
    int n,e;
    cin>>n>>e;
    vector<vector<int>>edges;

    for(int i=0;i<e;i++){
        vector<int>x(3);
        for(int j=0;j<3;j++){
            cin>>x[j];
        }
        edges.push_back(x);
    }

    // sorting on the basis of wt
    sort(edges.begin(),edges.end(),comp);
    DSU disjointset(n);

    int sum=0;
    for(auto e:edges){
        int u=e[0];
        int v=e[1];
        int wt=e[2];

        if(disjointset.findpar(u)!=disjointset.findpar(v)){
            disjointset.Union(u,v);
            sum+=wt;
            cout<<u<<" "<<v<<" "<<wt<<endl;
        }
    }
    cout<<sum<<endl;  
}