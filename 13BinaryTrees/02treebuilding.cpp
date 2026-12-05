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
the curr element of the preorder (idxth element) is the root of the subtree.

from inorder we find where the curr element's pos.
left side of that is start to pos-1 is left subtree 
and same for the right 
*/
// tree building
int search(int inorder[],int start,int end,int curr){
    for(int i=start;i<=end;i++){
        if(inorder[i]==curr){
            return i;
        }
    }
    return -1;
}
static int idx=0;
node* buildtree_preorder(int inorder[],int preorder[],int start,int end){
    if(start>end){
        return NULL;
    }
    
    int curr=preorder[idx];
    idx++;
    node* n=new node(curr);

    if(start==end){
        return n;
    }

    int pos=search(inorder,start,end,curr);
    n->left=buildtree_preorder(inorder,preorder,start,pos-1);
    n->right=buildtree_preorder(inorder,preorder,pos+1,end);
}

// int search(int inorder[],int start,int end,int curr){
//     for(int i=start;i<=end;i++){
//         if(inorder[i]==curr){
//             return i;
//         }
//     }
//     return -1;
// }
// int size;
// static int idx=size-1;
node* buildtree_postorder(int inorder[],int postorder[],int start,int end){
    if(start>end){
        return NULL;
    }
    
    int curr=postorder[idx];
    idx--;
    node* n=new node(curr);

    if(start==end){
        return n;
    }

    int pos=search(inorder,start,end,curr);
    n->right=buildtree_postorder(inorder,postorder,pos+1,end);
    n->left=buildtree_postorder(inorder,postorder,start,pos-1);
}

int main(){

}