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

/*
flatten the tree like in one direction only right or left
flatten right and left 
find tail of the left subtree 
join the right subtree to tail of left subtree
*/
void flatten(node* root){
    if(root==NULL||(root->left==NULL&&root->right==NULL)){
        return;
    }
    flatten(root->left);
    flatten(root->right);
    node* leftTail= root->left;
    while(leftTail->right!=NULL){
        leftTail=leftTail->right;
    }
    node* temp=root->right;
    root->right=root->left;
    root->left=NULL;
    leftTail->right=temp;
}

int main(){
    
}