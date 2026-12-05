#include<bits/stdc++.h>
using namespace std;

int search(vector<pair<int,int>>v,int key){
    int l=0;
    int h=v.size()-1;
    while(l<=h){
        int m = l+(h-l)/2;
        if(v[m].second<=key){
            l=m+1;
        }
        else{
            h=m-1;
        }
    }
    return (l<v.size()?l:-1);
}
vector<int> leftmostBuildingQueries(vector<int>& heights, vector<vector<int>>& queries) {
    const int N = 1e5;
    int n=heights.size();
    vector<pair<int,int>>g[N];
    vector<pair<int,int>>st;
    for(int i=n-1;i>=0;i--){
        if(st.empty()){

        }
        else if(st.back().second>heights[i]){
            g[i]=st;
        }
        else{
            while(!st.empty() && st.back().second<=heights[i]){
                st.pop_back();
            }
            if(!st.empty()){
                g[i]=st;
            }
        }
        st.push_back({i,heights[i]});
    }
    for(int i=0;i<n;i++){
        for(auto child:g[i]){
            cout<<child.second<<" ";
        }
        cout<<endl;
    }
    vector<int>ans(queries.size(),-1);
    for(int j=0;j<queries.size();j++){
        int u=queries[j][0];
        int v=queries[j][1];
        if(u>v){
            swap(u,v);
        }
        if(heights[u]<heights[v]){
            ans[j]=v;
        }
        else{
            int key = heights[u];
            ans[j]=search(g[v],key);
        }
    }
    return ans;
}

int solve(int i,vector<int>&nums,int sum,int target){
    if(i==nums.size()){
        if(sum==target){
            return 1;
        }
        return 0;
    }
    return solve(i+1,nums,sum,target)+solve(i+1,nums,sum+nums[i],target);
}
// int findTargetSumWays(vector<int>& nums, int target) {
//     return solve(0,nums,0,target);
// }
int findTargetSumWays(vector<int>& nums, int target) {
    // int n=nums.size(),sum=0;
    // for(int i=0;i<n;i++){
    //     sum+=nums[i];
    // }
    // vector<vector<int>>t(n+1,vector<int>(2*sum+1,0));
    // t[0][sum+nums[0]]=1;
    // t[0][sum-nums[0]]=1;
    // for(int i=1;i<n;i++){
    //     for(int j=-sum;j<=sum;j++){
    //         if(t[i-1][j+sum]>0){
    //             t[i][j+sum+nums[i]]+=t[i-1][j+sum];
    //             t[i][j+sum-nums[i]]+=t[i-1][j+sum];
    //         }
    //     }
    // }
    // for(int i=0;i<n;i++){
    //     for(int j=0;j<=2*sum;j++){
    //         cout<<t[i][j]<<" ";
    //     }
    //     cout<<endl;
    // }
    // return abs(target)>sum?0:t[n-1][target+sum];

    int n=nums.size(),sum=0;
    for(int i=0;i<n;i++){
        sum+=nums[i];
    }
    vector<int>t(sum+1,0);
    vector<int>prev;
    t[0]=1;
    for(int i=0;i<=sum;i++){
        cout<<t[i]<<" ";
    }
    cout<<endl;
    prev=t;
    for(int i=1;i<=n;i++){
        for(int j=0;j<=sum;j++){
            if(j-nums[i-1]>=0){
                t[j]=prev[j-nums[i-1]]+prev[j];
            }
            else{
                t[j]=prev[j];
            }
        }
        for(int i=0;i<=sum;i++){
            cout<<t[i]<<" ";
        }
        cout<<endl;
        prev=t;
    }
    return abs(target)>sum?0:t[(target+sum)/2];
}


int solve(int i,int ct,vector<int>&presum,int k, vector<vector<int>>&memo){
    int n=presum.size();
    if(ct==3){
        return 0;
    }
    if(i>=n){
        return INT_MIN;
    }

    if(memo[i][ct]!=-1){
        return memo[i][ct];
    }

    int taken = presum[i]+solve(i+k,ct+1,presum,k,memo);
    int nottaken = solve(i+1,ct,presum,k,memo);

    return memo[i][ct]=max(taken,nottaken);
}
void maxSumOfThreeSubarrays(vector<int>& nums, int k) {
    int n = nums.size();
    vector<int>presum;
    int curr=0;
    for(int i=0;i<k;i++){
        curr+=nums[i];
    }
    presum.push_back(curr);
    for(int i=k;i<n;i++){
        curr+=nums[i];
        curr-=nums[i-k];
        presum.push_back(curr);
    }
    vector<vector<int>>memo(presum.size(),vector<int>(3,-1));
    solve(0,0,presum,k,memo);
    for(auto me:memo){
        for(auto m:me){
            cout<<m<<" ";
        }
        cout<<endl;
    }
}

    string shiftingLetters(string s, vector<vector<int>>& shifts) {
        int n=s.length();
        vector<int>v(n,0);

        for(auto shift:shifts){
            int i = shift[0];
            int j = shift[1];

            int dir = shift[2];

            if(dir==0){
                v[i]--;
                if(j<n-1){
                    v[j+1]++;
                }
            }else{
                v[i]++;
                if(j<n-1){
                    v[j+1]--;
                }
            }
        }

        for(int i=1;i<n;i++){
            v[i]+=v[i-1];
        }
        for(int i=0;i<n;i++){
            cout<<v[i]<<" ";
        }
        cout<<endl;

        for(int i=0;i<n;i++){
            int charval = s[i];
            charval = charval+(26+(v[i]%26));
            while(charval>'z'){
                charval-=26;
            }
            s[i]=charval;
        }

        return s;
    }


    bool check(string &s, string &t,vector<vector<int>>&lpsall,int it){
        vector<int>lps = lpsall[it];
        int i=0,j=0;
        while(i<t.length()){
            if(t[i]==s[j]){
                i++;
                j++;
            }
            else{
                if(j!=0){
                    j=lps[j-1];
                }
                else{
                    i++;
                }
            }
            if(j==s.length()){
                return true;
            }
        }
        return false;
    }
    vector<string> stringMatching(vector<string>& words) {
        int n = words.size();
        vector<vector<int>>lps(n);
        for(int k=0;k<n;k++){
            int m = words[k].length();
            vector<int>x(m,0);
            for(int i=1;i<m;i++){
                int j=x[i-1];
                while(j>0 && words[k][i]!=words[k][j]){
                    j=x[j-1];
                }
                if(words[k][i]==words[k][j]){
                    j++;
                }
                x[i]=j;
            }
            lps[k]=x;
        }
        for(auto l:lps){
            for(auto a:l){
                cout<<a<<" ";
            }
            cout<<endl;
        }
        vector<string>ans;
        for(int i=0;i<n;i++){
            for(int j=0;j<n;j++){
                if(i!=j && words[i].length()<=words[j].length()){
                    if(check(words[j],words[i],lps,j)){
                        ans.push_back(words[i]);
                    }
                }
            }
        }
        return ans;
    }

class Node{
    Node* child[26];
    public:
    int freq;
    Node(){
        for(int i=0;i<26;i++){
            child[i]=NULL;
        }
        freq=0;
    }
    bool isContains(char c){
        return child[c-'a']==NULL;
    }
    void create(char c){
        child[c-'a'] = new Node();
    }

    Node* next(char c){
        return child[c-'a'];
    }
    
};
class Trie{
    Node* root;
    public:
    Trie(){
        root = new Node();
    }

    void insert(string &s){
        Node* curr = root;
        for(int i=0;i<s.length();i++){
            if(!curr->isContains(s[i])){
                curr->create(s[i]);
            }
            curr = curr->next(s[i]);
            curr->freq++;
        }
    }
    int startswith(string &s){
        Node* curr = root;
        int mnfreq = INT_MAX;
        int i;
        for(i=0;i<s.length();i++){
                            cout<<s[i]<<endl;
            if(curr->isContains(s[i])){
                cout<<s[i]<<endl;
                curr=curr->next(s[i]);
                mnfreq=min(curr->freq,mnfreq);
            }
            else break;
        }
        return i==s.length()?mnfreq:0;
    }
};

bool canBeValid(string s, string locked) {
        stack<pair<char,int>>st;
        for(int i=0;i<s.length();i++){
            if(s[i]=='('){
                cout<<i<<endl;
                st.push({s[i],i});
            }
            else{
                if(st.empty()){
                    if(locked[i]=='1'){
                        return false;
                    }
                    else{
                        
                cout<<i<<endl;
                        st.push({'(',i});
                    }
                }
                else{
                    if(locked[i]=='1'){
                        st.pop();
                    }
                    else{
                        
                cout<<i<<endl;
                        st.push({'(',i});
                    }
                }
            }
        }
        cout<<s.length()<<endl;
        cout<<st.size()<<endl;;
        int ct=0;
        cout<<st.top().second<<endl;
        while(!st.empty()){
            auto curr = st.top();
            st.pop();
            cout<<curr.second<<" "<<ct<<endl;
            if(locked[curr.second] == '0'){
                ct++;
            }
            else{
                ct--;
            }
            if(ct<0){
                cout<<"neg "<<curr.second<<endl;
                return false;
            }
        }
        if(ct%2==1){
            cout<<"odd "<<ct<<endl;
            return false;
        }
        return true;
    }


    int getsetbits(int n){
        int ct=0;
        while(n){
            n=n&(n-1);
            ct++;
        }
        return ct;
    }
    int getbit(int num,int i){
        return (num&(1<<i))!=0;
    }
    int minimizeXor(int num1, int num2) {
        int n = getsetbits(num2);
        cout<<n<<endl;
        int ans=0;
        stack<int>st;
        int i;
        for(i=31; i>=0 && n>0 ; i--){
            ans=ans<<1;
            int curr = getbit(num1,i);
            cout<<i<<" "<<curr<<endl;
            if(curr == 1){
                ans++;
                n--;
            }
            else{
                st.push(i);
            }
        }
        while(i>=0){
            ans = ans<<1;
            i--;
        }
        cout<<ans<<endl;
        while(!st.empty() && n>0){
            int i=st.top();
            st.pop();
            ans = ans|(1<<i);
            cout<<ans<<" "<<i<<endl;
            n--;
        }
        return ans;
    }
    bool check(int x,int y,vector<vector<int>>& grid){
        int n=grid.size();
        int m=grid[0].size();

        for(int i=0;i<n && i!=x;i++){
            if(grid[i][y]==1){
                cout<<"y";
                cout<<i<<endl;
                return true;
            }
        }
        for(int j=0;j<m && j!=y ;j++){
            if(grid[x][j]==1){
                cout<<"x";
                cout<<j<<endl;
                return true;
            }
        }
        return false;
    }
    int countServers(vector<vector<int>>& grid) {
        int n=grid.size();
        int m=grid[0].size();
        int ans=0;
        for(int i=0;i<n;i++){
            for(int j=0;j<m;j++){
                if(grid[i][j]==1){
                    if(check(i,j,grid)){
                        ans++;
                    }
                }
            }
        }
        return ans;
    }
    int isSafe(int k,vector<vector<int>>& graph,vector<int>& safe,vector<bool>& vis){
        cout<<k<<endl;
        if(safe[k]!=-1){
            return safe[k];
        }
        vis[k]=1;
        for(int i=0;i<graph[k].size();i++){
            if(vis[graph[k][i]]==0 && isSafe(graph[k][i],graph,safe,vis)==0){
                vis[k]=0;
                return safe[k]=0;
            }
        }
        vis[k]=0;
        return safe[k]=1;
    }
    vector<int> eventualSafeNodes(vector<vector<int>>& graph) {
        int n = graph.size();
        vector<int>ans;
        vector<int>safe(n,-1);
        vector<bool>vis(n,0);
        for(int i=0;i<n;i++){
            if(isSafe(i,graph,safe,vis)==1){
                ans.push_back(i);
            }
        }
        return ans;
    }
int main(){
    // short int arr[3] ={12,14,19};

    // cout<< &arr[0]<<endl;
    // cout<< &arr[1]<<endl;
    // cout<< &arr[2]<<endl;

    // int x=20;

    // cout<< ::x<<endl;
    
    // int n;
    // cin>>n;
    // vector<int>a(n);
    // for(int i=0;i<n;i++){
    //     cin>>a[i];
    // }
    // int m;
    // cin>>m;
    // vector<vector<int>>q(m);
    // for(int i=0;i<m;i++){
    //     vector<int>x(2);
    //     cin>>x[0];
    //     cin>>x[1];
    //     q[i]=x;
    // }
    // vector<int>ans = leftmostBuildingQueries(a,q);
    // for(auto &x:ans){
    //     cout<<x<<" ";
    // }
    // cout<<endl;
    vector<vector<int>> v={
        {1,2},
        {2,3},
        {5},
        {0},
        {5},
        {},
        {}
    };
    vector<int>ans=eventualSafeNodes(v);

    for(int i=0;i<7;i++){
        cout<<ans[i]<<" ";
    }

}