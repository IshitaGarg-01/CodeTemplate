#include<bits/stdc++.h>
using namespace std;

const int MOD=1e9+7;

//sqrt
int sqrt(int n){
    int l=1,r=n;
    int ans=-1;
    while(l<=r){
        int mid=l+(r-l)/2;
        if(mid*mid<=n){
            ans=mid;
            l=mid+1;
        }
        else{
            r=mid-1;
        }
    }
    return ans;
}

// exponent  n^k
int pow(int n,int k, int limit=MOD){
    long long int ans=1;
    while(k>0){
        if(k%2==1){
            ans=(ans*n)%limit;
            k--;
        }
        else{
            n=(n*n)%limit;
            k/=2;
        }
    }
    return ans;
}
// If limits are giving issue like cannot include even in long long range,
// fallback to iterative approach
int pow(int n,int k, int limit=MOD){
    long long int ans=1;
    while(k>0){
        if(ans>=limit){
            break;
        }
        ans=(ans*n)%limit;
        k--;
    }
    return ans;
}

int kthroot(int n,int k){
    int l=1,r=n;
    int ans=-1;
    while(l<=r){
        int mid=l+(r-l)/2;
        if(pow(mid,k,MOD)<=n){
            ans=mid;
            l=mid+1;
        }
        else{
            r=mid-1;
        }
    }
    return ans;
}

int main(){

}