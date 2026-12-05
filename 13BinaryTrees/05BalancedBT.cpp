#include<bits/stdc++.h>
using namespace std;

class node{
    public:
    int data;
    node* right;
    node* left;
    node(int val){
        data=val;
        right=NULL;
        left=NULL;
    }
};
// checking if left and right subtree is balanced and checking finally if the node is balanced
// passing the height as pointer just like daimeter calculation
bool isbalanced(node *root, int* height){
    if(root==NULL){
        return true;
    }
    int lh=0,rh=0;
    if(!isbalanced(root->left,&lh)){
        return false;
    }
    if(!isbalanced(root->right,&rh)){
        return false;
    }

    *height=max(lh,rh)+1;
    if(abs(lh-rh)<=1){
        return true;
    }
    else{
        return false;
    }
}

int main(){

}