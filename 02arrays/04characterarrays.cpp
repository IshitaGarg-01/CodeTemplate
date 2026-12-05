#include<bits/stdc++.h>
using namespace std;

int main(){
    char arr[100]="apple";
    // here the ending of the array is determined by \0 (null element)
    int i=0;

    while(arr[i]!='\0'){
        cout<<arr[i]<<" ";
    }

    cin>>arr;
    cout<<arr;
}