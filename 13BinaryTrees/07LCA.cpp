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

// LCA method 1 using backtracking to find path
bool getpath(node* root,int n1,vector<int>&path){
    if(root==NULL){
        return false;
    }
    path.push_back(root->data);
    if(root->data==n1){
        return true;
    }
    if(getpath(root->left,n1,path)||getpath(root->right,n1,path)){
        return true;
    }
    path.pop_back();
    return false;
}
int lca(node* root,int n1,int n2){
    vector<int>path1,path2;

    if(!getpath(root,n1,path1)||!getpath(root,n2,path2)){
        return -1;
    }
    int ans;
    for(ans=0;ans<path1.size()&&ans<path2.size();ans++){
        if(path1[ans]!=path2[ans]){
            return path1[ans-1];
        }
    }
}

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

int main(){

}