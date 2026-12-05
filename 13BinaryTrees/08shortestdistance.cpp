#include<bits/stdc++.h>
using namespace std;

class node{
    public:
    int data;
    node *right;
    node *left;
    node(int val){
        data=val;
        right=NULL;
        left=NULL;
    }
};

// LCA method2 optimsed method
// get LCA from left subtree/ right subtree, if both NULL, return NULL,
// if both non NULL return root, showing that one side contains n1 and other n2.
// if one non NULL, return that side's LCA
node* LCA(node* root,node* n1,node* n2){
    if(root==NULL){
        return NULL;
    }
    if(root==n1||root==n2){
        return root;
    }
    node* left=LCA(root->left,n1,n2);
    node* right=LCA(root->right,n1,n2);
    if(left!=NULL&&right!=NULL){
        return root;
    }
    if(left==NULL&&right==NULL){
        return NULL;
    }
    if(left!=NULL){
        return left;
    }
    return right;
}

// distance finding
int findDist(node* root,node* n1,int dist){
    if(root==NULL){
        return -1;
    }
    if(root==n1){
        return dist;
    }
    int left=findDist(root->left,n1,dist+1);
    if(left!=-1){
        return left;
    }
    int right=findDist(root->right,n1,dist+1);
    if(right!=-1){
        return right;
    }
}

// shortest distance
int shortestDist(node* root,node* n1,node* n2){
    node* l=LCA(root,n1,n2);
    int d1=findDist(l,n1,0);
    int d2=findDist(l,n2,0);
    return d1+d2;
}

int main(){

}