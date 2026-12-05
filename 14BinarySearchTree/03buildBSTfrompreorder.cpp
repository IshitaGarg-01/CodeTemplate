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

// buildin the BST from preorder
/*
make first element as root, 
now for left subtree, add element give the limits as min to key,
similarly for right subtree limits are key to max.
if the element doesnt comes in the range, skip it as NULL.
*/
node* constructBST(int preorder[],int *preorderidx,int key,int min,int max,int n){
    if(*preorderidx>=n){
        return NULL;
    }
    node* root=NULL;
    if(key>min&&key<max){
        root=new node(key);
        *preorderidx=*preorderidx+1;
        if(*preorderidx<n){
            root->left=constructBST(preorder,preorderidx,preorder[*preorderidx],min,key,n);
        }
        if(*preorderidx<n){
            root->right=constructBST(preorder,preorderidx,preorder[*preorderidx],key,max,n);
        }
    }
    return root;
}

int main(){

}