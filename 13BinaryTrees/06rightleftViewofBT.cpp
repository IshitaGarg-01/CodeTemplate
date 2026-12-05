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

// right view of BT
vector<int> rightview(node* root){
    vector<int>ans;
    queue<node*>q;
    if(root==NULL){
        q.push(root);
    }
    while(!q.empty()){
        int n=q.size();
        for(int i=0;i<n;i++){
            node* curr=q.front();
            q.pop();
            if(i==n-1){
                ans.push_back(curr->data);
            }
            if(curr->left!=NULL){
                q.push(curr->left);
            }
            if(curr->right!=NULL){
                q.push(curr->right);
            }
        }
    }
    return ans;
}

// left view
vector<int> leftview(node* root){
    vector<int>ans;
    queue<node*>q;
    if(root==NULL){
        q.push(root);
    }
    while(!q.empty()){
        int n=q.size();
        for(int i=0;i<n;i++){
            node* curr=q.front();
            q.pop();
            if(i==0){
                ans.push_back(curr->data);
            }
            if(curr->left!=NULL){
                q.push(curr->left);
            }
            if(curr->right!=NULL){
                q.push(curr->right);
            }
        }
    }
    return ans;
}

int main(){

}