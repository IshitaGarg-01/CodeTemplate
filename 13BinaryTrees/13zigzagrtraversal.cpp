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

// zigzag traversal
/*
refer video
*/
vector<int> zigzag(node* root){
    vector<int>ans;
    stack<node*>currl;
    stack<node*>nextl;
    bool leftToRight=true;
    currl.push(root);
    while(!currl.empty()){
        node* temp=currl.top();
        currl.pop();
        if(temp){
            ans.push_back(temp->data);
        }
        if(leftToRight){
            if(temp->left){
                nextl.push(temp->left);
            }
            if(temp->right){
                nextl.push(temp->right);
            }
        }
        else{
            if(temp->right){
                nextl.push(temp->right);
            }
            if(temp->left){
                nextl.push(temp->left);
            }
        }
        if(currl.empty()){
            leftToRight=!leftToRight;
            swap(currl,nextl);
        }
    }
    return ans;
}

int main(){

}