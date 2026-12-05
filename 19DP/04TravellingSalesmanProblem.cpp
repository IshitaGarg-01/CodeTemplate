/*

Travelling Salesman Problem is a NP-hard problem.

we are given a weighted graph and we need to find the minimum weight Hamiltonian cycle.
i.e., a cycle that visits each vertex exactly once and returns to the starting vertex.

*/
#include<bits/stdc++.h>
using namespace std;

// backtracking solution
// keep a visited array to keep track of the vertices we have visited.
int tsp_backtracking_helper(int pos, vector<int>&vis, vector<vector<int>>& cost, int cnt){
    int n=cost.size();
    if(cnt==n){
        // we have visited all the vertices, now we need to return to the starting vertex
        return cost[pos][0];
    }
    int ans=INT_MAX;
    for(int i=1;i<n;i++){
        if(vis[i]==0){
            vis[i]=1;
            ans=min(ans,cost[pos][i]+tsp_backtracking_helper(i,vis,cost,cnt+1));
            // backtrack
            vis[i]=0;
        }
    }
    return ans;
}
int tsp_backtracking(vector<vector<int>>& cost){
    int n=cost.size();
    vector<int>vis(n,0);
    vis[0]=1;
    return tsp_backtracking_helper(0,vis,cost,1);
}// time complexity: O(n!)

// Very Important optimization:
// If i want to use recursion here, it will be too slow since i have to make multiple copies of the visited array, for each recursive call.
// Instead of keeping a visited array, we can have a bitmask.
// consider it as a string of bits, but in int form. each bit represents whether the vertex is visited or not.
int tsp_recursion_helper(int pos, int vis_mask, vector<vector<int>>& cost){
    int n=cost.size();
    if(vis_mask==(1<<n)-1){ // check all are set bits.
        return cost[pos][0];
    }
    int ans=INT_MAX;
    for(int i=1;i<n;i++){
        if((vis_mask & (1<<i)) == 0){ // check that the bit is not set.
            ans = min(ans, cost[pos][i] + tsp_recursion_helper(i, vis_mask | (1<<i), cost));
            // vis_mask | (1<<i) is marking the i-th bit as set, and we didn't need to backtrack since we are not modifying the vis_mask.
        }
    }
    return ans;
}
int tsp_recursion(vector<vector<int>>& cost){
    int n=cost.size();
    int mask=1; // visited 0th vertex
    int pos=0;
    return tsp_recursion_helper(pos,mask,cost);
}// time complexity: O(n!)

// Now comes the DP solution.
// memoization approach.
int tsp_memoization_helper(int pos, int vis_mask, vector<vector<int>>& cost, vector<vector<int>>& memo){
    int n=cost.size();
    if(vis_mask==(1<<n)-1){
        return cost[pos][0];
    }
    if(memo[pos][vis_mask]!=-1){
        return memo[pos][vis_mask];
    }
    int ans=INT_MAX;
    for(int i=1;i<n;i++){
        if((vis_mask & (1<<i)) == 0){
            ans = min(ans, cost[pos][i] + tsp_memoization_helper(i, vis_mask | (1<<i), cost, memo));
        }
    }
    return memo[pos][vis_mask]=ans;
}
int tsp_memoization(vector<vector<int>>& cost){
    int n=cost.size();
    vector<vector<int>>memo(n,vector<int>(1<<n,-1));
    int pos=0;
    int mask=1;
    return tsp_memoization_helper(pos,mask,cost,memo);
}// time complexity: O(n^2 * 2^n)

int main(){
    return 0;
}