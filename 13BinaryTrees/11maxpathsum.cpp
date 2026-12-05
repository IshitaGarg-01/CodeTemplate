#include<bits/stdc++.h>
using namespace std;

class node{
    public:
    int data;
    node *left;
    node *right;
    node(int val){
        data=val;
        left=NULL;
        right=NULL;
    }
};

// max path
/*
get maximum path sum passing from left/right child
now supposing curr node is part of path, 
so returning the max of node, node+leftmax,node+rightmax -->(singlepathsum)
but for calculating the ans, curr node can also be a LCA of two paths, 
so for answer we also maximize the node+left+right.
*/
int maxPathSumUtil(node* root,int &ans){
    if(root==NULL){
        return 0 ;
    }
    int left = maxPathSumUtil ( root-> left , ans ) ;
    int right = maxPathSumUtil ( root-> right , ans ) ;
    int nodeMax = max ( max ( root-> data , root-> data + left + right ) ,
                        max ( root-> data + left , root-> data + right ) ) ;
    ans=max(ans,nodeMax);
    int singlePathSum =  max ( root-> data , max ( root-> data + left , root-> data + right ) );
    return singlePathSum;
}
int maxPathSum ( node * root ) {
    int ans = INT_MIN;
    maxPathSumUtil ( root , ans ) ;
    return ans ;
}

int main(){
    
}