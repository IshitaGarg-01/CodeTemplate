#include<bits/stdc++.h>
using namespace std;

# define ll long long

int main(){
    ll t;
    cin>>t;
    while(t--){
        string s;
        cin>>s;

        //  1 2 3 4
        // 4 12 24 32 44

        // 12 32
        ll n=s.length();
        ll ct=0;

        ll ans=0;
        vector<int>v;
        for(int i=n-1;i>=0;i--){
            if(s[i]=='2'){
                ct++;
            }
            else if(s[i]=='4'){
                ans++;
            }
            else{
                if(ct!=0) v.push_back(ct);
            }
        }
        ll x=0;
        if(v.size()>0){
            x=v.back();
        }

        cout<<ans+min((ll)v.size(),x)<<endl;

        // 1 1 1 2
        // 2 2 1 0

    }
}
