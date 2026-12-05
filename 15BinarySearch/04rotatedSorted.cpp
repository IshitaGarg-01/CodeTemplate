#include<bits/stdc++.h>
using namespace std;

/*
determine the sorted part, where it is !!!
6 7 1 2 3 4 5
*/
int rotatedSearch(int arr[],int n,int key){
    int l=0,r=n-1;
    int ans=-1;
    while(l<=r){
        int mid=l+(r-l)/2;
        if(arr[mid]==key){
            ans=mid;
            break;
        }
        if(arr[l]>arr[mid]){
            if(arr[mid]<key && key<=arr[r]){
                l=mid+1;
            }
            else{
                r=mid-1;
            }
        }
        else{
            if(arr[l]<=key && key<arr[mid]){
                r=mid-1;
            }
            else{
                l=mid+1;
            }
        }
    }
    return ans;
}

/*
only complication when we can't find sorted part is
3 1 2 3 3 3 3
or
3 3 3 3 1 2 3
because l = mid = r
so shrink the search space
*/
int rotatedSearchDuplicate(int arr[],int n,int key){
    int l=0,r=n-1;
    int ans=-1;
    while(l<=r){
        int mid=l+(r-l)/2;
        if(arr[mid]==key){
            ans=mid;
            break;
        }
        if(arr[l]==arr[mid] && arr[mid]==arr[r]){
            l++;
            r--;
        }
        else if(arr[l]>arr[mid]){
            if(arr[mid]<key && key<=arr[r]){
                l=mid+1;
            }
            else{
                r=mid-1;
            }
        }
        else{
            if(arr[l]<=key && key<arr[mid]){
                r=mid-1;
            }
            else{
                l=mid+1;
            }
        }
    }
    return ans;
}

// point it is rotated, or minimum element or number of times it is rotated
int minimumelement(int arr[],int n){
    int l=0,r=n-1;
    int ans=-1;
    while(l<=r){
        int mid=l+(r-l)/2;
        if(arr[(mid-1)%n]>=arr[mid] && arr[mid]<=arr[(mid+1)%n]){
            ans=mid;
            break;
        }
        if(arr[l]<=arr[mid]){
            l=mid+1;
        }
        else{
            r=mid-1;
        }
    }
    return ans;
}

// or a better way to do it is, eliminate the sorted part by just capturing the
// minimum while running the loop
int minimum(int arr[], int n){
    int l=0, r=n-1;
    int ans=INT_MAX;
    while(l<=r){
        int mid=l+(r-l)/2;

        // Optimization
        if(arr[l] <= arr[r]){
            // already sorted
            ans=min(ans, arr[l]);
            break;
        }

        if(arr[l] <= arr[mid]){
            // sorted part = left part
            ans=min(ans, arr[l]);
            l=mid+1;
        }
        else{
            ans=min(ans, arr[mid]);
            r=mid-1;
        }
    }
    return ans;
}

// with Duplicates
int minimum(int arr[], int n){
    int l=0, r=n-1;
    int ans=INT_MAX;
    while(l<=r){
        int mid=l+(r-l)/2;

        // Fix for duplicate
        // 3 1 3 3 3 case messes up our code. so best to reduce the search space
        if(arr[l] == arr[mid] && arr[mid] == arr[r]){
            ans=min(ans, arr[mid]);
            l++;
            r--;
            continue;
        }

        if(arr[l] <= arr[mid]){
            // sorted part = left part
            ans=min(ans, arr[l]);
            l=mid+1;
        }
        else{
            ans=min(ans, arr[mid]);
            r=mid-1;
        }
    }
    return ans;
}

int main(){

}