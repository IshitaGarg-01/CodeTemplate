#include<bits/stdc++.h>
using namespace std;

/*
approach with brute force
then optimise by multiset (not heaps because removal would be tough)
finally optimise with deque
*/
vector<int> approach2(vector<int>arr,int k){
    int n=arr.size();
    vector<int>ans;
    multiset<int,greater<int>>s;
    for(int i=0;i<k;i++){
        s.insert(arr[i]);
    }
    ans.push_back(*s.begin());
    for(int i=k;i<n;i++){
        s.erase(s.lower_bound(arr[i-k]));// lower bound because it will only delete the first occurence of a[i-k]
        s.insert(arr[i]);
        ans.push_back(*s.begin());
    }
    return ans;
}// nlogn
vector<int> slidingWindowMaximum(vector<int>arr,int k){
    int n=arr.size();
    vector<int>ans;
    deque<int>q;
    // should be in incresing order, so that q.front is maximum
    for(int i=0;i<k;i++){
        while(!q.empty() && arr[i]>arr[q.back()]){
            q.pop_back();
        }
        q.push_back(arr[i]);
    }
    ans.push_back(arr[q.front()]);
    for(int i=k;i<n;i++){
        if(q.front()==i-k){
            q.pop_front();
        }
        while(!q.empty() && arr[i]>arr[q.back()]){
            q.pop_back();
        }
        q.push_back(arr[i]);
        ans.push_back(arr[q.front()]);
    }
    return ans;
}// O(n)
int main(){

}