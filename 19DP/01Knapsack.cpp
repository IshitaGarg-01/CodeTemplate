#include <bits/stdc++.h>
const int MO = 1e9 + 7;
#define ll long long int
#define vll vector<ll>
#define fastio()                      \
    ios_base::sync_with_stdio(false); \
    cin.tie(NULL);                    \
    cout.tie(NULL)
#define MOD 1000000007
#define MOD1 998244353
#define INF 1e18
#define nline "\n"
#define pb push_back
#define ppb pop_back
#define mp make_pair
#define ff first
#define ss second
#define PI 3.141592653589793238462
#define set_bits __builtin_popcountll
#define sz(x) ((int)(x).size())
#define all(x) (x).begin(), (x).end()
using namespace std;

ll knapsack_recursive(ll wt[],ll val[],ll w,ll n){
    if(n==0||w==0){
        return 0;
    }
    if(wt[n-1]<=w){
        return (max(val[n-1]+knapsack_recursive(wt,val,w-wt[n-1],n-1),
                knapsack_recursive(wt,val,w,n-1))
            );
    }
    else{
        return knapsack_recursive(wt,val,w,n-1);
    }
}

ll static memo[102][1002];

ll knapsack_memoization(ll wt[],ll val[],ll w,ll n){
    if(n==0||w==0){
        return 0;
    }
    if(memo[n][w]!=-1){
        return memo[n][w];
    }
    if(wt[n-1]<=w){
        return memo[n][w]=(max(val[n-1]+knapsack_memoization(wt,val,w-wt[n-1],n-1),
                knapsack_memoization(wt,val,w,n-1))
            );
    }
    else{
        return memo[n][w]=knapsack_memoization(wt,val,w,n-1);
    }
}

ll knapsack(ll wt[],ll val[],ll w,ll n){
    ll t[n+1][w+1];

    for(ll i=0;i<=n;i++){
        for(ll j=0;j<=w;j++){
            if(i==0||j==0){
                t[i][j]=0;
            }
        }
    }
    for(ll i=1;i<=n;i++){
        for(ll j=1;j<=w;j++){
            if(wt[i-1]<=j){
                t[i][j]=max(val[i-1]+t[i-1][j-wt[i-1]],t[i-1][j]);
            }
            else{
                t[i][j]=t[i-1][j];
            }
        }
    }

    return t[n][w];
}

bool subsetSum(ll a[],ll n,ll sum){

    bool t[n+1][sum+1];

    for (ll i = 0; i <= n; i++)
        t[i][0] = true;
    for (ll i = 1; i <= sum; i++)
        t[0][i] = false;

    for(ll i=1;i<n+1;i++){
        for(ll j=1;j<sum+1;j++){
            if(a[i-1]<=j){
                t[i][j]=t[i-1][j-a[i-1]]||t[i-1][j];     // or le liya true ya false ka
            }
            else{
                t[i][j]=t[i-1][j];
            }
        }
    }

    return t[n][sum];
}
bool equalSumPartition(ll a[],ll n){
    ll sum=0;
    for(ll i=0;i<n;i++){
        sum+=a[i];
    }

    if(sum%2!=0){
        return false;
    }
    sum/=2;
    bool t[n+1][sum+1];               // just sum/2 hai ya nahi wo check kiya

    for (ll i = 0; i <= n; i++)
        t[i][0] = true;
    for (ll i = 1; i <= sum; i++)
        t[0][i] = false;

    for(ll i=1;i<n+1;i++){
        for(ll j=1;j<sum+1;j++){
            if(a[i-1]<=j){
                t[i][j]=t[i-1][j-a[i-1]]||t[i-1][j];
            }
            else{
                t[i][j]=t[i-1][j];
            }
        }
    }

    return t[n][sum];
}

ll CountSubset(ll a[],ll n,ll sum){

    ll t[n+1][sum+1];

    for (ll i = 0; i <= n; i++)
        t[i][0] = 1;
    for (ll i = 1; i <= sum; i++)
        t[0][i] = 0;

    for(ll i=1;i<n+1;i++){
        for(ll j=1;j<sum+1;j++){
            if(a[i-1]<=j){
                t[i][j]=t[i-1][j-a[i-1]]+t[i-1][j];     // bass + kar diya or ko
            }
            else{
                t[i][j]=t[i-1][j];
            }
        }
    }
    return t[n][sum];
}

ll MinSubsetSum(ll a[],ll n){

    ll sum=0;
    for(ll i=0;i<n;i++){
        sum+=a[i];
    }

    bool t[n+1][sum+1];

    for (ll i = 0; i <= n; i++)
        t[i][0] = true;
    for (ll i = 1; i <= sum; i++)
        t[0][i] = false;

    for(ll i=1;i<n+1;i++){
        for(ll j=1;j<sum+1;j++){
            if(a[i-1]<=j){
                t[i][j]=t[i-1][j-a[i-1]]||t[i-1][j];
            }
            else{
                t[i][j]=t[i-1][j];
            }
        }
    }

    ll count=INT64_MAX;
    for(ll i=0;i<=sum/2;i++){
        if(t[n][i]==true){
            count=min(count,sum-2*i);             // last row se jo exist kar rahe hai usse
        }                                         // s1=sum-s2;
                                                  // diff=sum-s2-s2;
    }

    return count;
}

ll CountSubsetDiff(ll a[],ll n,ll diff){
    ll sum=0;
    for(ll i=0;i<n;i++){
        sum+=a[i];
    }
    if((sum+diff)%2!=0){                    // s1-s2=diff
        return 0;                           // s1+s2=sum
    }                                       // s1=sum+diff/2;
    ll x=(sum+diff)/2;
    return CountSubset(a,n,x);
}

int targetSum(vector<int>nums,int target){
    vector<int>a;
    int sum=0;
    for(int i=0;i<nums.size();i++){
        sum+=nums[i];
        if(nums[i]!=0){
            a.push_back(nums[i]);                   // 0 wali terms ka dhyan rakhna hai
        }
    }
    int n=a.size();
    if((target+sum)%2==1){
        return 0;
    }
    int s1;
    if(target>=0){
        s1=(target+sum)/2;
    }else{
        s1=(sum-target)/2;
    }
    vector<vector<int>>t(n+1,vector<int>(s1+1,0));
    for (int i = 0; i <= n; i++)
        t[i][0] = 1;
    for(int i=1;i<=n;i++){
        for(int j=1;j<=s1;j++){
            if(a[i-1]<=j){
                t[i][j]=t[i-1][j-a[i-1]]+t[i-1][j];
            }
            else{
                t[i][j]=t[i-1][j];
            }
        }
    }
    return pow(2,nums.size()-n)*t[n][s1];
}

ll unbounded_knapsack(ll wt[],ll val[],ll w,ll n){
    ll t[n+1][w+1];

    for(ll i=0;i<=n;i++){
        for(ll j=0;j<=w;j++){
            if(i==0||j==0){
                t[i][j]=0;
            }
        }
    }
    for(ll i=1;i<=n;i++){
        for(ll j=1;j<=w;j++){
            if(wt[i-1]<=j){
                t[i][j]=max(val[i-1]+t[i][j-wt[i-1]],t[i-1][j]);    // yahan change hai i-1->i
            }
            else{
                t[i][j]=t[i-1][j];
            }
        }
    }

    return t[n][w];
}

// Rod cutting problem -> same hai upar wale code se

// coin sum maximum no. of ways (bank se nikalwa rahe hai)
ll CoinSumMaximumWays(ll a[],ll n,ll sum){
    ll t[n+1][sum+1];

    for (ll i = 0; i <= n; i++)
        t[i][0] = 1;
    for (ll i = 1; i <= sum; i++)
        t[0][i] = 0;

    for(ll i=1;i<n+1;i++){
        for(ll j=1;j<sum+1;j++){
            if(a[i-1]<=j){
                t[i][j]=t[i][j-a[i-1]]+t[i-1][j];     // bass + kar diya or ko
            }                                         // aur i-1->i kar diya
            else{
                t[i][j]=t[i-1][j];
            }
        }
    }
    return t[n][sum];
}
// ordered
int coinchange(vector<int> &A, int B) {
    const int M=1e6+7;
    int n=A.size();
    int t[B+1]={0};
    t[0]=1;
    for(int j=0;j<n;j++){
        for(int i=1;i<=B;i++){
            if(A[j]<=i){
                (t[i]+=t[i-A[j]])%=M;
            }
        }
    }
    return t[B];
}
// unordered
int coinchange2(vector<int> &A, int B) {
    const int M=1e6+7;
    int n=A.size();
    int t[B+1]={0};
    t[0]=1;
    for(int i=1;i<=B;i++){
        for(int j=0;j<n;j++){
            if(A[j]<=i){
                (t[i]+=t[i-A[j]])%=M;
            }
        }
    }
    return t[B];
}
//coin sum minimum no. of coins ************************************************************
ll CoinSumMinimumCoins(ll a[],ll n, ll sum){
    ll t[n+1][sum+1];
    for(ll i=0;i<=sum;i++){
        t[0][i]=INT64_MAX-1;
    }
    for(ll i=1;i<=n;i++){
        t[i][0]=0;
    }

    for(ll i=1;i<=sum;i++){
        if(i%a[0]==0){
            t[1][i]=i/a[0];
        }
        else{
            t[1][i]=INT64_MAX-1;
        }
    }

    for(ll i=2;i<=n;i++){
        for(ll j=1;j<=sum;j++){
            if(a[i-1]<=j){
                t[i][j]=min(1+t[i][j-a[i-1]],t[i-1][j]);
            }else{
                t[i][j]=t[i-1][j];
            }
        }
    }
    if(t[n][sum]==INT64_MAX-1){
        return -1;
    }
    return t[n][sum];
}
ll CoinSumMinimumCoins2(ll a[],ll n, ll sum){
    vector<ll>t(sum+1,INT64_MAX);
    t[0]=0;
    for(int i=1;i<=sum;i++){
        for(int j=0;j<n;j++){
            if(i>=a[j]){
                t[i]=min(1+t[i-a[j]],t[i]);
            }
        }
    }
    return t[sum];
}

ll dicecombination(ll n){
    ll t[n+1]={0};
    t[0]=1;
    for(ll i=1;i<=n;i++){
        for(ll j=1;j<=6;j++){
            if(i>=j){
                (t[i]+=t[i-j])%=MO;
            }
        }
    }
    return t[n];
    // t[x]=t[x-1]+t[x-2]+t[x-3]+t[x-4]+t[x-5]+t[x-6];
}
// ***************************************************************************************
int main(){
    memset(memo,-1,sizeof(memo));
    ll n,sum;
    cin>>n>>sum;
    ll a[n];
    for(ll i=0;i<n;i++){
        cin>>a[i];
    }
    cout<<CoinSumMinimumCoins(a,n,sum)<<endl;
    return 0;
}
