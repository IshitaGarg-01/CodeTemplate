#include<bits/stdc++.h>
using namespace std;

class node{
    public:
    int data;
    node* left;
    node* right;
    node(int val){
        data=val;
        left=NULL;
        right=NULL;
    }
};

/*
update the ans if all conditions meet 
else only update curr size.
*/
struct Info{
    int size;
    int mx;
    int mn;
    int ans;
    bool isBST;
};
Info largestBSTinBT(node * root ){
    if ( root == NULL ) {
        return {0 , INT_MIN , INT_MAX , 0 , true};
    }
    if ( root-> left == NULL && root-> right == NULL ) {
        return {1 , root-> data , root-> data , 1 , true};
    }
    Info leftInfo = largestBSTinBT ( root-> left ) ;
    Info rightInfo = largestBSTinBT ( root-> right ) ;
    
    Info curr;
    curr.size=(1+leftInfo.size+rightInfo.size);
    if(leftInfo.isBST && rightInfo.isBST && leftInfo.mx<root->data && rightInfo.mn>root->data){
        curr.mn = min(leftInfo.mn , min ( rightInfo.mn , root-> data ) ) ;
        curr.mx = max(rightInfo.mx , max ( leftInfo.mx , root-> data ) ) ;
        curr.ans = curr.size;
        curr.isBST = true ;
        return curr;
    }
    else{
        curr.ans=max(leftInfo.ans,rightInfo.ans);
        curr.isBST=false;
        return curr;
    }
}

int main(){

}