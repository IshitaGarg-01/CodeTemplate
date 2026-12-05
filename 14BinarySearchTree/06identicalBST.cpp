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

// identical BSTs
bool ident(node* root1,node* root2){
    if(root1==NULL&&root2==NULL){
        return true;
    }
    if(root1!=NULL&&root2!=NULL){
        bool flag1=0,flag2=0,flag3=0;
        if(root1->data==root2->data){
            flag1=1;
        }
        if(ident(root1->left,root2->left)){
            flag2=1;
        }
        if(ident(root1->right,root2->right)){
            flag3=1;
        }
        if(flag1&&flag2&&flag3){
            return true;
        }
    }
    return false;
}

int main(){

}