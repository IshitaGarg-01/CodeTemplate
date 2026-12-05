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
4 cases
if left and right NULL --> simple delete
if left or right NULL --> remove curr and add left or right (bcz )
else --> find inorder successor and swap and delete
*/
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

node* inorderSucc(node* root){
    node* temp=root;
    while(temp->left!=NULL){
        temp=temp->left;
    }
    return temp;
}
node* deleteBST(node* root,int key){
    if(key<root->data){
        return root->left = deleteBST(root->left,key);
    }
    else if(key>root->data){
        return root->right = deleteBST(root->right,key);
    }
    else{
        if(root->left==NULL){
            node* temp=root->right;
            free(root);
            return temp;
        }
        else if(root->right==NULL){
            node* temp=root->left;
            free(root);
            return temp;
        }
        else{
            node* temp=inorderSucc(root->right);
            root->data=temp->data;
            root->right=deleteBST(root->right,temp->data);
        }
        return root;
    }
}

int main(){

}