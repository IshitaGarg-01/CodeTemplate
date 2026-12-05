#include<bits/stdc++.h>
using namespace std;

/*

multiple of 2 = ends with 0,2,4,6,8
multiple of 4 = last 2 digits muliple of 4
multiple of 3 = sum divisible by 3
multiple of 5 = ends with 0 or 5
multiple of 9 = sum divisible by 9

*/

string dectobin(int n){
    string s;
    while(n>0){
        s+=(n%2)+'0';
        n/=2;
    }
    reverse(s.begin(),s.end());
    return s;
}

int reversenum(int n){
    int ans=0;
    while(n>0){
        ans=ans*10+n%10;
        n/=10;
    }
    return ans;
}

int fib(int n){
    int t1=0;
    int t2=1;
    int t3;
    for(int i=0;i<n;i++){
        t3=t1+t2;
        t1=t2;
        t2=t3;
    }
    return t3;
}

bool isprime(int n){
    if(n==1){
        return 0;
    }
    for(int i=2;i*i<=n;i++){
        if(n%i==0){
            return 0;
        }
    }
    return 1;
}

void sieve(int n){
    int prime[100007]={0};

    prime[0]=1;
    prime[1]=1;

    for(int i=2;i<=n;i++){
        if(prime[i]==0){
            for(int j=i*i;j<=n;j+=i){
                prime[i]=1;
            }
        }
    }

    for(int i=2;i<=n;i++){
        if(prime[i]==0){
            cout<<i<<" ";
        }
    }
}

void primeFator(int n){
    int spf[100007]={0};

    for(int i=2;i<=n;i++){
        spf[i]=i;
    }

    for(int i=2;i<=n;i++){
        if(spf[i]==i){
            for(int j=i*i;j<=n;j+=i){
                if(spf[j]==j){
                    spf[j]=i;
                }
            }
        }
    }

    while(n!=1){
        cout<<spf[n]<<" ";
        n/=spf[n];
    }
}

// inclusion exclusion principle === first + second - both

// euclid algorithm
int gcd(int a,int b){
    while(b!=0){
        int rem=a%b;
        a=b;
        b=rem;
    }
    return a;
}

int main(){
    cout<<reversenum(1002)<<endl;
}