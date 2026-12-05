#include <bits/stdc++.h>
const int MO = 1e9 + 7;
#define ll long long int
#define vll vector<ll>
#define all(x) (x).begin(), (x).end()
using namespace std;

/*

MCM has a standard formula

if you want i..j, you can take k from i to j-1,

then
dp[i][j] = min(dp[i][k]+dp[k+1][j]+arr[i-1]*arr[k]*arr[j], dp[i][j])


*/

ll MCM_r(ll arr[],ll i,ll j){
    if(i>=j){
        return 0;
    }
    ll ans=INT64_MAX;
    for(ll k=i;k<=j-1;k++){
        ll temp=MCM_r(arr,i-1,j)+MCM_r(arr,i,j-1)+arr[i-1]*arr[k]*arr[j];
        ans=min(temp,ans);
    }
    return ans;
}

ll static memo[102][1002];
ll MCM(ll arr[],ll i,ll j){// starting from 1 to n-1
    if(i>=j){
        return 0;
    }
    if(memo[i][j]!=-1){
        return memo[i][j];
    }
    ll ans=INT64_MAX;
    for(ll k=i;k<=j-1;k++){
        ll temp=MCM(arr,i,k)+MCM(arr,k+1,j)+arr[i-1]*arr[k]*arr[j];
        ans=min(temp,ans);
    }
    return memo[i][j]=ans;
}

bool ispalindrome(string s,ll i,ll j){
    if(i>=j){
        return true;
    }
    while(i<j){
        if(s[i]!=s[j]){
            return 0;
        }
        i--;
        j++;
    }
    return 1;
}
ll pallindromicPartioning_r(string s,ll i,ll j){
    if(i>=j){
        return 0;
    }
    if(ispalindrome(s,i,j)){
        return 0;
    }
    ll ans=INT64_MAX;
    for(ll k=i;k<j;k++){
        ll temp=pallindromicPartioning_r(s,i,k)+pallindromicPartioning_r(s,k+1,j)+1;
        ans=min(ans,temp);
    }
    return ans;
}

ll static memopp[102][1002];
ll pallindromicPartioning(string s,ll i,ll j){
    if(i>=j){
        return 0;
    }
    if(ispalindrome(s,i,j)){
        return 0;
    }
    if(memopp[i][j]!=-1){
        return memo[i][j];
    }
    ll ans=INT64_MAX;
    for(ll k=i;k<j;k++){
        ll temp=pallindromicPartioning(s,i,k)+pallindromicPartioning(s,k+1,j)+1;
        ans=min(ans,temp);
    }
    return memo[i][j]=ans;
}

// Further Optimization
ll pallindromicPartioning(string s,ll i,ll j){
    if(i>=j){
        return 0;
    }
    if(ispalindrome(s,i,j)){
        return 0;
    }
    if(memopp[i][j]!=-1){
        return memopp[i][j];
    }
    ll ans=INT64_MAX;
    for(ll k=i;k<j;k++){
        ll left=-1,right=-1;
        if(memopp[i][k]!=-1){
            left=memopp[i][k];
        }else{
            left=pallindromicPartioning(s,i,k);
            memopp[i][k]=left;
        }
        if(memopp[k+1][j]!=-1){
            left=memopp[k+1][j];
        }else{
            left=pallindromicPartioning(s,k+1,j);
            memopp[i][k]=right;
        }
        ll temp=left+right+1;
        ans=min(ans,temp);
    }
    return memopp[i][j]=ans;
}

ll parenthesization_r(string s,ll i,ll j,bool istrue){
    if(i>j){
        return true;
    }
    if(i==j){
        if(istrue){
            return s[i]=='T';
        }else{
            return s[i]=='F';
        }
    }
    ll ans=0;
    for(ll k=i+1;k<=j-1;k+=2){
        ll lT=parenthesization_r(s,i,k-1,true);
        ll lF=parenthesization_r(s,i,k-1,false);
        ll rT=parenthesization_r(s,i,k-1,true);
        ll rF=parenthesization_r(s,i,k-1,false);

        if(s[k]=='&'){
            if(istrue){
                return ans=ans+(lT*rT);
            }else{
                return ans=ans+(lT*rF)+(lF*rT)+(lF*rF);
            }
        }
        else if(s[k]=='|'){
            if(istrue){
                return ans=ans+(lT*rT)+(lT*rF)+(lF*rT);
            }else{
                return ans=ans+(lF*rF);
            }
        }
        else{
            if(istrue){
                return ans=ans+(lT*rF)+(lF*rT);
            }else{
                return ans=ans+(lT*rT)+(lF*rF);
            }
        }
    }
    return ans;
}

unordered_map<string,ll>mp;
ll parenthesization(string s,ll i,ll j,bool istrue){
    if(i>j){
        return true;
    }
    if(i==j){
        if(istrue){
            return s[i]=='T';
        }else{
            return s[i]=='F';
        }
    }
    string temp=to_string(i)+" "+to_string(j)+" "+to_string(istrue);
    if(mp.find(temp)!=mp.end()){
        return mp[temp];
    }
    ll ans=0;
    for(ll k=i+1;k<=j-1;k+=2){
        ll lT=parenthesization(s,i,k-1,true);
        ll lF=parenthesization(s,i,k-1,false);
        ll rT=parenthesization(s,i,k-1,true);
        ll rF=parenthesization(s,i,k-1,false);

        if(s[k]=='&'){
            if(istrue){
                ans=ans+(lT*rT);
            }else{
                ans=ans+(lT*rF)+(lF*rT)+(lF*rF);
            }
        }
        else if(s[k]=='|'){
            if(istrue){
                ans=ans+(lT*rT)+(lT*rF)+(lF*rT);
            }else{
                ans=ans+(lF*rF);
            }
        }
        else{
            if(istrue){
                ans=ans+(lT*rF)+(lF*rT);
            }else{
                ans=ans+(lT*rT)+(lF*rF);
            }
        }
    }
    return mp[temp]=ans;
}

// scrambled string
unordered_map<string,bool>mps;
bool scramble(string a,string b){
    if(a.compare(b)==0){
        return true;
    }
    if(a.length()<=1){
        return false;
    }

    string temp=a+" "+b;
    if(mps.find(temp)!=mps.end()){
        return mps[temp];
    }

    ll n=a.length();
    bool flag=false;
    for(ll i=1;i<n;i++){
        bool cond1=scramble(a.substr(0,i),b.substr(n-i,i))&scramble(a.substr(i,n-i),b.substr(0,n-i));
        bool cond2=scramble(a.substr(0,i),b.substr(0,i))&scramble(a.substr(i,n-i),b.substr(i,n-i));
        if(cond1||cond2){
            flag=true;
            break;
        }
    }

    return mps[temp]=flag;
}

ll egg[1001][1001];
ll eggdrop(ll e,ll f){
    if(f==0||f==1) return f;
    if(e==1) return f;

    if(egg[e][f]!=-1){
        return egg[e][f];
    }

    ll ans=INT64_MAX;
    for(ll k=1;k<=f;k++){
        ll tutgaya=-1,nahituta=-1;

        if(egg[e-1][k-1]!=-1){
            tutgaya=egg[e-1][k-1];
        }
        else{
            tutgaya=eggdrop(e-1,k-1);
            egg[e-1][k-1]=tutgaya;
        }

        if(egg[e][f-k]!=-1){
            nahituta=egg[e][f-k];
        }
        else{
            nahituta=eggdrop(e,f-k);
            egg[e][f-k]=nahituta;
        }

        ll temp=1+max(tutgaya,nahituta);
        ans=min(ans,temp);
    }

    return egg[e][f]=ans;
}

int main(){
    memset(memo,-1,sizeof(memo));
    memset(memopp,-1,sizeof(memopp));
    mp.clear();
    mps.clear();
    memset(egg,-1,sizeof(egg));


    return 0;
}

/* find i and j
find base condition
k loop limits
find ans from temp ans*/