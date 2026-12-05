#include<bits/stdc++.h>
using namespace std;


// For Range Queries and Point Updates
class SegmentTree{
private:
    vector<int>seg;
    int n;

public:
    SegmentTree(int n){
        this->n=n;
        seg.resize(4*n+1);
    }
    void build(int idx, int low, int high, vector<int>&arr){
        if(low==high){
            seg[idx]=arr[low];
            return;
        }
        int mid=(low+high)/2;
        build(2*idx+1,low,mid,arr); // left child
        build(2*idx+2,mid+1,high,arr); // right child
        seg[idx]=seg[2*idx+1]+seg[2*idx+2]; // sum of left and right child
    }
    int query(int idx, int low, int high, int ql, int qr){
        if(low>=ql && high<=qr){ // full overlap
            return seg[idx];
        }
        if(high<ql || low>qr){ // no overlap
            return 0;
        }
        int mid=(low+high)/2;
        int left=query(2*idx+1,low,mid,ql,qr); // left child
        int right=query(2*idx+2,mid+1,high,ql,qr); // right child
        return left+right; // sum of left and right child
    }
    void update(int idx, int low, int high, int pos, int val){
        if(low==high){
            seg[idx]=val;
            return;
        }
        int mid=(low+high)/2;
        if(pos<=mid){
            update(2*idx+1,low,mid,pos,val);
        }
        else{
            update(2*idx+2,mid+1,high,pos,val);
        }
        seg[idx]=seg[2*idx+1]+seg[2*idx+2]; // sum of left and right child
    }
};

// For Range Updates and Range Queries
class LazySegmentTree{
private:
    vector<int>seg;
    vector<int>lazy;
    int n;

public:
    LazySegmentTree(int n){
        this->n=n;
        seg.resize(4*n+1);
        lazy.resize(4*n+1);
    }
    void build(int idx, int low, int high, vector<int>&arr){
        if(low==high){
            seg[idx]=arr[low];
            return;
        }
        int mid=(low+high)/2;
        build(2*idx+1,low,mid,arr);
        build(2*idx+2,mid+1,high,arr);
        seg[idx]=seg[2*idx+1]+seg[2*idx+2]; // sum of left and right child
    }
    void propagate(int idx, int low, int high){
        if(lazy[idx]!=0){
            seg[idx]+=(high-low+1)*lazy[idx]; // update the current node (+lazy value for all nodes in the range, because we are using sum of values we have to multiply with the number of nodes in the range) (for max/min/xor/etc we don't need to multiply with the number of nodes in the range)
            if(low!=high){
                lazy[2*idx+1]+=lazy[idx]; // update the left child lazy
                lazy[2*idx+2]+=lazy[idx]; // update the right child lazy
            }
            lazy[idx]=0; // reset the current node lazy
        }
    }
    int query(int idx, int low, int high, int ql, int qr){
        propagate(idx,low,high); // propagate the lazy updates before any operation
        if(low>=ql && high<=qr){ // full overlap
            return seg[idx];
        }
        if(high<ql || low>qr){ // no overlap
            return 0;
        }
        int mid=(low+high)/2;
        int left=query(2*idx+1,low,mid,ql,qr); // left child
        int right=query(2*idx+2,mid+1,high,ql,qr); // right child
        return left+right; // sum of left and right child
    }

    void update(int idx, int low, int high, int ql, int qr, int val){
        propagate(idx,low,high); // propagate the lazy updates before any operation
        if(low>=ql && high<=qr){ // full overlap
            seg[idx]+=(high-low+1)*val; // update the current node (+val value for all nodes in the range, because we are using sum of values we have to multiply with the number of nodes in the range) (for max/min/xor/etc we don't need to multiply with the number of nodes in the range)
            if(low!=high){
                lazy[2*idx+1]+=val; // update the left child lazy
                lazy[2*idx+2]+=val; // update the right child lazy
            }
            return;
        }
        if(high<ql || low>qr){ // no overlap
            return;
        }
        int mid=(low+high)/2;
        update(2*idx+1,low,mid,ql,qr,val); // left child
        update(2*idx+2,mid+1,high,ql,qr,val); // right child
        seg[idx]=seg[2*idx+1]+seg[2*idx+2]; // sum of left and right child
    }
};


int main(){
    int n;
    cin>>n;
    vector<int>arr(n);
    for(int i=0;i<n;i++){
        cin>>arr[i];
    }
    return 0;
}