#include<bits/stdc++.h>
using namespace std;

// kth smallest or largest element type question 
// take maxheap or minheap respectively, and final complexity will be nlogk 

/* ****** impo ********
nearly sorted or ksorted array
a number in its sorted form can only differ in place by k only

4 3 5 6 7 3 3 6 2 1
<-k-^--k-->
so we can take a sliding window with a heap
*/
vector<int> ksorted(vector<int>arr,int k){
    int n=arr.size();
    priority_queue<int,vector<int>,greater<int>>minheap;
    for(int i=0;i<k;i++){
        minheap.push(arr[i]);
    }
    vector<int>ans;
    for(int i=k;i<n;i++){
        ans.push_back(minheap.top());
        minheap.pop();
        minheap.push(arr[i]);
    }
    while(!minheap.empty()){
        ans.push_back(minheap.top());
        minheap.pop();
    }
    return ans;
}

/*
median of running stream
median after each element is entered
*/
// finding median problem
priority_queue<int>maxheap;
priority_queue<int,vector<int>,greater<int>>minheap;
void insert(int x){
    if(minheap.size()==maxheap.size()){
        if(maxheap.size()==0){
            maxheap.push(x);
            return;
        }
        if(x<maxheap.top()){
            maxheap.push(x);
        }
        else{
            minheap.push(x);
        }
    }
    else{
        if(maxheap.size() > minheap.size()){
            if (x>=maxheap.top()){
                minheap.push ( x ) ;
            }
            else{
                int temp = maxheap.top();
                maxheap.pop ( ) ;
                minheap.push ( temp ) ;
                maxheap.push ( x ) ;
            }
        }
        else{
            if (x<=minheap.top()){
                maxheap.push ( x ) ;
            }
            else{
                int temp = minheap.top();
                minheap.pop ();
                maxheap.push (temp) ;
                minheap.push (x) ;
            }
        }
    }
}
double findMedian(){
    if(maxheap.size()==minheap.size()){
        return (maxheap.top()+minheap.top())/2.0;
    }
    else if(maxheap.size()>minheap.size()){
        return maxheap.top();
    }
    else{
        return minheap.top();
    }
}

/*
merge 3 or more sorted arrays
*/
// merge k osrted arrays
vector<int> merge(vector<vector<int>>a){
    int k=a.size();

    vector<int>idx(k,0);

    priority_queue<pair<int,int>,vector<pair<int,int>>,greater<pair<int,int>>>minheap;

    for(int i=0;i<k;i++){
        minheap.push({a[i][0],i});
    }

    vector<int>ans;

    while(!minheap.empty()){
        pair<int,int>x=minheap.top();
        minheap.pop();
        ans.push_back(x.first);
        if(idx[x.second]+1<a[x.second].size()){
            minheap.push({a[x.second][idx[x.second]+1],x.second});
        }
        idx[x.second]++;
    }
    return ans;
}

/*
connect ropes to minimize length
*/
// connect ropes problem
int connect(vector<int>v){
    int n=v.size();
    priority_queue<int,vector<int>,greater<int>>minheap;
    for(int i=0;i<n;i++){
        minheap.push(v[i]);
    }
    int ans=0;
    while(minheap.size()>1){
        int x=minheap.top();
        minheap.pop();
        int y=minheap.top();
        minheap.pop();
        ans+=x+y;
        minheap.push(x+y);
    }
    return ans;
}

void heapify(int A[], int n, int i)
{
   int largest = i; // Initialize largest as root
   int left_child = 2 * i + 1; // left = 2*i + 1
   int right_child = 2 * i + 2; // right = 2*i + 2

   // If left child is larger than root
   if (left_child < n && A[left_child] > A[largest])
       largest = left_child;

   // If right child is larger than largest so far
   if (right_child < n && A[right_child] > A[largest])
       largest = right_child;

   // If largest is not root
   if (largest != i) {
       swap(A[i], A[largest]);

       // Recursively heapify the affected sub-tree
       heapify(A, n, largest);
   }
}
// main function to do heap sort
void heap_sort(int A[], int n)
{
   // Build heap (rearrange array)
   for (int i = n / 2 - 1; i >= 0; i--)
       heapify(A, n, i);

   // One by one extract an element from heap
   for (int i = n - 1; i >= 0; i--) {
       // Move current root to end
       swap(A[0], A[i]);

       // call max heapify on the reduced heap
       heapify(A, i, 0);
   }
}

int main(){
    
}