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

// BSTs
node* insertBST(node* root,int val){
    if(root==NULL){
        node* n=new node(val);
        return n;
    }
    if(val<root->data){
        root->left=insertBST(root->left,val);
    }
    else{
        root->right=insertBST(root->right,val);
    }
}

// Search in BST
node* searchBST(node* root,int key){
    if(root==NULL){
        return NULL;
    }
    if(root->data==key){
        return root;
    }
    else if(key<root->data){
        return searchBST(root->left,key);
    }
    else{
        return searchBST(root->right,key);
    }
}

int main(){

}