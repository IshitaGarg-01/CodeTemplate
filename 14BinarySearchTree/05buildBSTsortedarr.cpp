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

// build BST from sorted array (sorted arram specifies it is the inorder of the BST)
/*
divide between half, 
first half is left subtree
second is right
middle element is root.
*/
node* buildBST(int arr[],int start,int end){
    if(start>end){
        return NULL;
    }
    int mid=start+(end-start)/2;
    node* root=new node(arr[mid]);
    root->left=buildBST(arr,start,mid-1);
    root->right=buildBST(arr,mid+1,end);
    return root;
}

int main(){

}