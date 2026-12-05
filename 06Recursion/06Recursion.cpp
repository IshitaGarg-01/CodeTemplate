#include<bits/stdc++.h>
using namespace std;

int fib(int n){
    if(n==0||n==1){
        return n;
    }
    return fib(n-1)+fib(n-2);
}

bool issorted(int arr[],int n){
    if(n==1){
        return 1;
    }
    return arr[0]<arr[1]&&issorted(arr+1,n-1);
}

string reverse(string s){
    if(s.length()==0){
        return "";
    }
    return reverse(s.substr(1))+s[0];
}

// tower of Hanoi
void TOH(int n,int A,int B,int C){
    if(n==0){
        return;
    }
    TOH(n-1,A,C,B);
    cout<<A<<" to "<<C<<endl;
    TOH(n-1,B,A,C);
}

void subseq(string s,string ans){
    if(s.length()==0){
        cout<<ans<<endl;
        return;
    }
    char ch=s[0];

    string ros=s.substr(1);
    subseq(ros,ans);
    subseq(ros,ans+ch);
}

void permute(string s,string ans){
    if(s.length()==0){
        cout<<ans<<endl;
        return;
    }
    for(int i=0;i<s.length();i++){
        char ch=s[i];
        string ros=s.substr(0,i)+s.substr(i+1);

        permute(ros,ans+ch);
    }
}

int numberofways(int s,int e){
    if(s>e){
        return 0;
    }
    if(s==e){
        return 1;
    }
    int ct=0;
    for(int i=1;i<=6;i++){
        ct+=numberofways(s+i,e);
    }
    return ct;
}

int tilingways(int n){   // tile of 2x1 and floor 2xn
    if(n==0){
        return 0;
    }
    if(n==1){
        return 1;
    }
    return tilingways(n-1)+tilingways(n-2);
}

int friendpairing(int n){    //take a person make him single or pair with someone
    if(n==0){
        return 0;
    }
    if(n==1){
        return 1;
    }
    return friendpairing(n-1)+n*friendpairing(n-2);
}

int knapsack(int wt[],int val[],int n,int w){
    if(n==0 || w==0){
        return 0;
    }
    if(wt[n-1]>w){
        return knapsack(wt,val,n-1,w);
    }
    else{
        return max(knapsack(wt,val,n-1,w),val[n-1]+knapsack(wt,val,n-1,w-wt[n-1]));
    }
}

int main(){
    cout<<numberofways(0,3);
}