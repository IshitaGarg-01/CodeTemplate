#include<bits/stdc++.h>
using namespace std;

class node{
    public:
    int data;
    node* left;
    node* right;
    node(int x){
        data=x;
        left=NULL;
        right=NULL;
    }
};

/*
push root into q and a NULL
loop until queue empty, when we encounter a non-null value push left and right
else push a NULL value into q marking a end of the level and 
push all the previous values of curr level into a 2d vector 
clear the curr level vector.
*/
// bfs in BT
vector<vector<int>>levels;
vector<int>l;
void bfs(node* root){
    if(root==NULL){
        return;
    }

    queue<node*>q;
    q.push(root);
    q.push(NULL);
    
    int level=0;
    while(!q.empty()){
        node* n=q.front();
        q.pop();
        if(n!=NULL){
            l.push_back(n->data);
            if(n->left){
                q.push(n->left);
            }
            if(n->right){
                q.push(n->right);
            }
        }
        else if(!q.empty()){
            q.push(NULL);
            levels.push_back(l);
            l.clear();
            level++;
        }
    }
    levels.push_back(l);
    l.clear();
}
/*
simply recurse to left and right
*/
// dfs in BT
int countNodes(node *root){
    if(root==NULL){
        return 0;
    }
    return countNodes(root->left)+countNodes(root->right)+1; //can find sum if 1->node->val
}

int main(){

}