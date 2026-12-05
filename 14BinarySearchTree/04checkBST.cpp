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

//check BST
/*
3 conditions
check the node is in range,
check left subtree
check right subtree
*/
bool checkBST(node* root,node* min,node* max){
    if(root==NULL){
        return true;
    }
    if(min!=NULL&&root->data<=min->data){
        return false;
    }
    if(max!=NULL&&root->data>=max->data){
        return false;
    }
    bool leftvalid=checkBST(root->left,min,root);
    bool rightvalid=checkBST(root->right,root,max);
    return leftvalid && rightvalid;
}

int main(){

}