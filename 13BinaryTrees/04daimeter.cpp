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
for every node we have to get the height of left subtree and right subtree
and the daimeter with currnode in it will be 1+lfheight+rgheight
daimeter of the tree will be max(daimeter of left subtree/ right subtree / curr daimeter)
O()
*/
// height
int height(node*root){
    if(root==NULL){
        return 0;
    }
    return max(height(root->left),height(root->right))+1;
}

// Daimeter *********
// naive approach
int calcDiameter (node*root) {
    if(root==NULL){
        return 0;
    }
    int lHeight=height(root->left);
    int rHeight=height(root->right);
    int currDiameter = lHeight + rHeight + 1 ;
    int lDiameter = calcDiameter ( root->left ) ;
    int rDiameter = calcDiameter ( root->right ) ;
    return max ( currDiameter , max ( lDiameter , rDiameter ) ) ;
}
// opimised approach
/*
height is calculated differently from the main code increasing time complexity
that can be eliminated by using an extra pointer *height
*/
int Daimeter(node*root,int *height){
    if(root==NULL){
        *height=0;
        return 0;
    }
    int lh=0,rh=0;
    int ldaimeter=Daimeter(root->left,&lh);
    int rdaimeter=Daimeter(root->right,&rh);

    int curr=lh+rh+1;
    *height=max(lh,rh)+1;
    return max(curr,max(ldaimeter,rdaimeter));
}

// presum
void presum(node*root){
    if(root==NULL){
        return;
    }

    presum(root->left);
    presum(root->right);
    if(root->left!=NULL){
        root->data+=root->left->data;
    }
    if(root->right!=NULL){
        root->data+=root->right->data;
    }
}

int main(){

}