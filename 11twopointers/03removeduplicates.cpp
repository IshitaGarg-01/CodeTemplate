#include<bits/stdc++.h>
using namespace std;

/*
given a sorted array, remove duplicates in place
brute is using hashmap O(nlogn)
optimal -->
take a i pointer on 0, and j pointer on 1 

now
1 1 2 2 2 3 3
i j

1 1 2 2 2 3 3 
i   j

1 2 2 2 2 3 3
  i j

1 2 3 2 2 3 3
    i     j

returing the length of arr, that is i+1
*/

int removeDupliFromSortedArr(int arr[],int n){
    int i=0;
    for(int j=1;j<n;j++){
        if(arr[i]!=arr[j]){
            i++;
            arr[i]=arr[j];
        }
    }
    return i+1;
}

int main(){

}