#include <bits/stdc++.h>
const int MO = 1e9 + 7;
#define ll long long int
#define vll vector<ll>
#define all(x) (x).begin(), (x).end()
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

//traversals
/*
     1
   /   \
  2     3
 / \   / \
4   5 6   7

preorder is   1 2 4 5 3 6 7
inorder is    4 2 5 1 6 3 7
postorder is  4 5 2 6 7 3 1

*/
void preorder(node *root){
    if(root==NULL){
        return;
    }
    cout<<root->data<<" ";
    preorder(root->left);
    preorder(root->right);
}
void inorder(node *root){
    if(root==NULL){
        return;
    }
    inorder(root->left);
    cout<<root->data<<" ";
    inorder(root->right);
}
void postorder(node *root){
    if(root==NULL){
        return;
    }
    postorder(root->left);
    postorder(root->right);
    cout<<root->data<<" ";
}

struct TreeNode {
    int val;
    TreeNode *left;
    TreeNode *right;
    TreeNode() : val(0), left(nullptr), right(nullptr) {}
    TreeNode(int x) : val(x), left(nullptr), right(nullptr) {}
    TreeNode(int x, TreeNode *left, TreeNode *right) : val(x), left(left), right(right) {}
};

void print(TreeNode* root){
    queue<TreeNode*> q;
    q.push(root);
    while(!q.empty()){
        TreeNode* curr = q.front();
        q.pop();
        cout<<curr->val<<",";
        if(curr->left!= nullptr){
            q.push(curr->left);
        }
        if(curr->right!= nullptr){
            q.push(curr->right);
        }
    }
    cout<<endl;
}
void printQueue(deque<TreeNode*> q){
    deque<TreeNode*> temp = q;
    while(!temp.empty()){
        cout<<temp.front()->val<<" ";
        temp.pop_front();
    }
    cout<<endl;
}


TreeNode* reverseOddLevels(TreeNode* root) {
    bool flip = 1;
    deque<TreeNode*> q;
    deque<TreeNode*> prev;
    vector<int>currlevel;
    q.push_back(root);
    prev = q;
    q.push_back(nullptr);
    while(!q.empty()){
        TreeNode* curr = q.front();
        q.pop_front();
        if(curr== nullptr){
            printQueue(prev);
            printQueue(q);
            print(root);
            if(flip==1){
                reverse(currlevel.begin(),currlevel.end());
                int i=0;
                while(!prev.empty()){
                    int leftval = currlevel[i++];
                    int rightval = currlevel[i++];
                    TreeNode* prevCurr = prev.front();
                    prev.pop_front();
                    cout<<prevCurr->val<<" "<<leftval<<" "<<rightval<<endl;
                    prevCurr->left->val = leftval;
                    prevCurr->right->val = rightval;   
                }
            }
            currlevel.clear();
            print(root);
            flip = !flip;
            prev=q;
            if(!q.empty()){
                q.push_back(nullptr);
            }
        }
        else{
            if(curr->left!= nullptr){
                currlevel.push_back(curr->left->val);
                q.push_back(curr->left);
            }
            if(curr->right!= nullptr){
                currlevel.push_back(curr->right->val);
                q.push_back(curr->right);
            }
        }
    }
    return root;
}

int main(){
    // node* root=new node(1);
    // root->left=new node(2);
    // root->right=new node(3);
    // root->left->left=new node(4);
    // root->left->right=new node(5);
    // root->right->left=new node(6);
    // root->right->right=new node(7);
    
    // preorder(root);
    // cout<<endl;
    // inorder(root);
    // cout<<endl;
    // postorder(root);
    // return 0;


    TreeNode* root=new TreeNode(1);
    root->left=new TreeNode(2);
    root->right=new TreeNode(3);
    root->left->left=new TreeNode(4);
    root->left->right=new TreeNode(5);
    root->right->left=new TreeNode(6);
    root->right->right=new TreeNode(7);
    // root->left->left->left=new TreeNode(8);
    // root->left->right->left=new TreeNode(10);
    // root->right->left->left=new TreeNode(12);
    // root->right->right->left=new TreeNode(14);
    // root->left->left->right=new TreeNode(9);
    // root->left->right->right=new TreeNode(11);
    // root->right->left->right=new TreeNode(13);
    // root->right->right->right=new TreeNode(15);
    
    // print(root);
    root = reverseOddLevels(root);
    // print(root);


}