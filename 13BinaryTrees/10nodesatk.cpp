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

// nodes at distance k
/*
printing all nodes at k distance by 
start at root, if target is in left subtree, 
if found, print the curr node if distance from left child is k-1
else go in the right subtree and print all nodes at depth k-distance-2 
(2 is distance between left child and right child)
if the curr node is target, printing all nodes in subtree of target
*/
vector<int>nodesAtK;
void printSubtreeNodes(node* root,int k){
    if(root==NULL||k<0){
        return;
    }
    if(k==0){
        nodesAtK.push_back(root->data);
        return;
    }
    printSubtreeNodes(root->left,k-1);
    printSubtreeNodes(root->right,k-1);
}
int printAtK(node* root,node* target,int k){
    if(root==NULL){
        return -1;
    }
    if(root==target){
        printSubtreeNodes(target,k);
        return 0;
    }

    int dl=printAtK(root->left,target,k);
    if(dl!=-1){
        if(dl+1==k){
            nodesAtK.push_back(root->data);
        }
        else{
            printSubtreeNodes(root->right,k-dl-2);
        }
        return 1+dl;
    }

    int dr=printAtK(root->right,target,k);
    if(dr!=-1){
        if(dr+1==k){
            nodesAtK.push_back(root->data);
        }
        else{
            printSubtreeNodes(root->left,k-dr-2);
        }
        return 1+dr;
    }
    return -1;
}

int main(){

}