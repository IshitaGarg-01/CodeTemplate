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

// get all binary trees 
/*
make every node as root one at a time
and recurse
*/
vector<node*> getAllBinarytree(int start,int end){
    vector<node*> trees;
    if(start>end){
        trees.push_back(NULL);
        return trees;
    }
    for(int i=start;i<=end;i++){
        vector<node*>left_v=getAllBinarytree(start,i-1);
        vector<node*>right_v=getAllBinarytree(i+1,end);
        for(int j=0;j<left_v.size();j++){
            node* leftsubtree=left_v[j];
            for(int k=0;k<right_v.size();k++){
                node* rightsubtree=right_v[k];
                node* n=new node(i);
                n->left=leftsubtree;
                n->right=rightsubtree;
                trees.push_back(n);
            }
        }
    }
    return trees;
}

int main(){
    
}