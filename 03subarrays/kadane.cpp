#include<bits/stdc++.h>
using namespace std;

// maximum subarray sum
// brute force find all subarrays, find the maximum one (takes n^3 time)
// find presum array then itterate to find the maximum difference between two elements, take maximum with each element as well for subarray starting with arr[0]. (n^2)
// further optimisation is get the sum of elements up till now, if it is<0 make it 0 because it doesn't count the answer. O(n)
int MSS(int arr[],int n){

    int currsum=0;    // 0 means we can take any number of elements in subarray >=1, if you want to take atleast 2 element, then this 0 changes to arr[i] everywhere in the code.
    int maxisum=INT_MIN;

    for(int i=0;i<n;i++){         // for all negative arrays do it yourself
        currsum+=arr[i];
        maxisum=max(currsum,maxisum); // this is to take atleast one element, useful for all negative arrays
                                      // if empty subarray is allowed, then do this after checking currsum<0.
        if(currsum<0){
            currsum=0;
        }
    }
    return maxisum;
}

// maximum circular subarray sum
int MCSS(int arr[],int n){
    int nonwrappingsum=MSS(arr,n); // normally
    int wrappingsum;  // =totalsum-(noncontributing elements)

    int totalsum=0;
    for(int i=0;i<n;i++){
        totalsum+=arr[i];
        arr[i]=-arr[i];
    }

    wrappingsum=totalsum - ( - MSS(arr,n));

    return max(wrappingsum,nonwrappingsum);
}

int main(){

}