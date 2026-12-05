#include <bits/stdc++.h>
const int MO = 1e9 + 7;
#define ll long long int
#define vll vector<ll>
#define all(x) (x).begin(), (x).end()
using namespace std;

ll LCS_recursive(string x,string y,ll n,ll m){
    if(n==0||m==0){
        return 0;
    }
    if(x[n-1]==y[m-1]){
        return 1+LCS_recursive(x,y,n-1,m-1);
    }
    else{
        return max(LCS_recursive(x,y,n-1,m),LCS_recursive(x,y,n,m-1));
    }
}

ll static memo[102][1002];
ll LCS_memoized(string x,string y,ll n,ll m){
    if(n==0||m==0){
        return 0;
    }
    if(memo[n][m]!=-1){
        return memo[n][m];
    }

    if(x[n-1]==y[m-1]){
        return memo[n][m]=1+LCS_memoized(x,y,n-1,m-1);
    }
    else{
        return memo[n][m]=max(LCS_memoized(x,y,n-1,m),LCS_memoized(x,y,n,m-1));
    }
}

// common subsequence
ll LCS(string text1,string text2){
    int n=text1.length();
    int m=text2.length();
    vector<vector<int>>t(n+1,vector<int>(m+1,0));
    
    for(int i=1;i<=n;i++){
        for(int j=1;j<=m;j++){
            if(text1[i-1]==text2[j-1]){
                t[i][j]=1+t[i-1][j-1];
            }
            else{
                t[i][j]=max(t[i-1][j],t[i][j-1]);
            }
        }
    }
    return t[n][m];
}

ll LongCommonSubstring(string x,string y,ll n,ll m){
    ll t[n+1][m+1];
    for(ll i=0;i<=n;i++){
        for(ll j=0;j<=m;j++){
            if(i==0||j==0){
                t[i][j]=0;
            }
        }
    }
    ll result=0;
    for(ll i=1;i<=n;i++){
        for(ll j=1;j<=m;j++){
            if(x[i-1]==y[j-1]){
                t[i][j]=1+t[i-1][j-1];
                result=max(result,t[i][j]);
            }
            else{
                t[i][j]=0;
            }
        }
    }
    return result;
}

string printLCS(string x,string y,ll n,ll m){
    ll t[n+1][m+1];
    for(ll i=0;i<=n;i++){
        for(ll j=0;j<=m;j++){
            if(i==0||j==0){
                t[i][j]=0;
            }
        }
    }
    for(ll i=1;i<=n;i++){
        for(ll j=1;j<=m;j++){
            if(x[i-1]==y[j-1]){
                t[i][j]=1+t[i-1][j-1];
            }
            else{
                t[i][j]=max(t[i-1][j],t[i][j-1]);
            }
        }
    }
    string result="";
    ll i=n,j=m;
    while(i>0&&j>0){
        if(x[i-1]==y[j-1]){
            result+=x[i-1];
            i--;
            j--;
        }
        else{
            if(t[i-1][j]>t[i][j-1]){
                i--;
            }
            else{
                j--;
            }
        }
    }
    reverse(all(result));
    return result;
}

// shortest common supersequence
ll ShortCSupersequence(string x,string y,ll n,ll m){
    return n+m-LCS(x,y);
}

void minIandD(string x,string y,ll n,ll m){
    ll a=LCS(x,y);
    ll del=n-a;
    ll inst=m-a;
    cout<<del<<" "<<inst<<endl;
}

// longest pallindromic subsequence
ll LongpallindromicSubSeq(string x,ll n){
    string y=x;
    reverse(all(y));
    return LCS(x,y);
}

// minimum insertion and deletion to make it a pallindrome
ll minDelPallindrome(string x,ll n){
    return n-LongpallindromicSubSeq(x,n);
}

string printSCS(string x,string y,ll n,ll m){
    ll t[n+1][m+1];
    for(ll i=0;i<=n;i++){
        for(ll j=0;j<=m;j++){
            if(i==0||j==0){
                t[i][j]=0;
            }
        }
    }
    for(ll i=1;i<=n;i++){
        for(ll j=1;j<=m;j++){
            if(x[i-1]==y[j-1]){
                t[i][j]=1+t[i-1][j-1];
            }
            else{
                t[i][j]=max(t[i-1][j],t[i][j-1]);
            }
        }
    }
    string result="";
    ll i=n,j=m;
    while(i>0&&j>0){
        if(x[i-1]==y[j-1]){
            result+=x[i-1];
            i--;
            j--;
        }
        else{
            if(t[i-1][j]>t[i][j-1]){
                result+=x[i-1];
                i--;
            }
            else{
                result+=y[j-1];
                j--;
            }
        }
    }
    reverse(all(result));
    return result;
}

// LCS but reapeating
ll LCSRepeating(string x,ll n){
    string y=x;
    ll t[n+1][n+1];
    for(ll i=0;i<=n;i++){
        for(ll j=0;j<=n;j++){
            if(i==0||j==0){
                t[i][j]=0;
            }
        }
    }
    for(ll i=1;i<=n;i++){
        for(ll j=1;j<=n;j++){
            if(x[i-1]==y[j-1]&&i!=j){
                t[i][j]=1+t[i-1][j-1];
            }
            else{
                t[i][j]=max(t[i-1][j],t[i][j-1]);
            }
        }
    }
    return t[n][n];
}

// sequence pattern matching, check if x is a subsequence of y
bool SPM(string x,string y,ll n,ll m){
    string a=printLCS(x,y,n,m);
    if(x==a){
        return 1;
    }
    return 0;
}

// min insertion to make it a pallindrome
ll minIPallindromic(string x,ll n){
    ll a=LongpallindromicSubSeq(x,n);
    return n-a;
}

//longestPallindromicsubstring
ll longPallindromicSubstring(string s){
    int n=s.length();
    vector<vector<int>>t(n,vector<int>(n,0));
    int ans=0;
    int maxlength=1,start=0;
    for(int i=0;i<n;i++){
        t[i][i]=1;
        ans++;
        if(s[i]==s[i+1]){
            t[i][i+1]=1;
            ans++;
            start=i;
            maxlength=2;
        }
    }
    for(int k=3;k<=n;k++){
        for(int i=0;i<=n-k;i++){
            int j=i+k-1;
            if(s[i]==s[j]&&t[i+1][j-1]==1){
                ans++;
                t[i][j]=1;
                if(k>maxlength){
                    maxlength=k;
                    start=i;
                }
            }
        }
    }
    // ans is count of pallindromic substrings
    // s.substr(start,maxlength) is the longest substring
    return maxlength;

}
//longestPallindromicsubsequence
ll longPallindromicSubsequence(string s){
    int n=s.length();
    vector<vector<int>>t(n,vector<int>(n,0));
    vector<vector<int>>ct(n,vector<int>(n,0));
    for(int i=0;i<n;i++){
        t[i][i]=1;
        ct[i][i]=1;
        if(s[i]==s[i+1]){
            t[i][i+1]=2;
            ct[i][i+1]=3;
        }
        else{
            t[i][i+1]=1;
            ct[i][i+1]=2;
        }
    }
    for(int k=3;k<=n;k++){
        for(int i=0;i<=n-k;i++){
            int j=i+k-1;
            if(s[i]==s[j]){
                t[i][j]=2+t[i+1][j-1];
                ct[i][j]=ct[i+1][j]+ct[i][j-1]+1;
            }
            else{
                t[i][j]=max(t[i+1][j],t[i][j-1]);
                ct[i][j]=ct[i+1][j]+ct[i][j-1]-ct[i+1][j-1];
            }
        }
    }
    // ct is the count of pallindromic subsequences
    // t is the max length of pallindromic subsequences
    return t[0][n-1];
}

//LIS
ll lis(ll arr[], ll n){
    ll lis[n];
    lis[0] = 1;
    ll maxlength=0,lastidx=0;
    ll trace[n];
    trace[0]=0;
    for (ll i = 1; i < n; i++) {
        lis[i] = 1;
        trace[i]=i;
        for (ll j = 0; j < i; j++){
            if (arr[i] > arr[j] && lis[i] < lis[j] + 1){
                lis[i] = lis[j] + 1;
                trace[i]=j;
            }
        }
        if(lis[i]>maxlength){
            maxlength=lis[i];
            lastidx=i;
        }
    }
    vector<int>print;
    while(true){
        print.push_back(arr[lastidx]);
        if(trace[lastidx]==lastidx){
            break;
        }
        lastidx=trace[lastidx];
    }
    reverse(print.begin(),print.end());
    for(int i=0;i<print.size();i++){
        cout<<print[i]<<" ";
    }
    cout<<endl;
    return maxlength;
}

int maxProduct(const vector<int> &A) {
    int n=A.size();
    int mxend=A[0];
    int mnend=A[0];
    int mxtillNow=A[0];
    
    for(int i=1;i<n;i++){
        int temp=max(A[i],max(A[i]*mxend,A[i]*mnend));
        mnend=min(A[i],min(A[i]*mxend,A[i]*mnend));
        mxend=temp;
        mxtillNow=max(mxtillNow,mxend);
    }
    return mxtillNow;
}

int lengthOfLIS(vector<int>& nums) {
    int n=nums.size();
    int dp[n+1];
    for(int i=0;i<=n;i++){
        dp[i]=INT_MAX;
    }
    dp[0]=INT_MIN;
    for(int i=0;i<n;i++){
        int idx=upper_bound(dp,dp+n+1,nums[i])-dp;
        if(nums[i]>dp[idx-1] && nums[i]<dp[idx]){
            dp[idx]=nums[i];
        }
    }
    for(int i=n;i>=0;i--){
        if(dp[i]!=INT_MAX){
            return i;
        }
    }
    return 0;
}
int main(){
    memset(memo,-1,sizeof(memo));
    
    ll a[]={1,3,2,4,7,6};
    cout<<lis(a,6);

    return 0;
}