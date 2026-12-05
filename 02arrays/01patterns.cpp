#include<bits/stdc++.h>
using namespace std;

// presums/premax/premin types
// record breaking day
vector<int> RBD(int arr[],int n){
    int presum[n]={0};
    presum[0]=arr[0];

    vector<int>ans(n,0);

    if(n==1){
        if(arr[0]!=0){
            ans[0]=1;
        }
        return ans;
    }
    for(int i=1;i<n-1;i++){
        if(arr[i]>presum[i-1] && arr[i]>arr[i+1]){
            ans[i]=1;
        }
        presum[i]=max(presum[i-1],arr[i]);
    }

    if(arr[0]!=0 && arr[0]>arr[1]){
        ans[0]=1;
    }

    if(arr[n-1]>presum[n-2]){
        ans[n-1]=1;
    }

    return ans;
}

// two pointers
// longest arithmatic subarray
int LAS(int arr[],int n){
    if(n<2){
        return -1;
    }

    int i=0;
    int j=1;

    int curr=2;
    int currdiff=arr[j]-arr[i];
    int len=2;


    while(j<n-1){
        if(arr[j+1]-arr[j]==currdiff){
            curr++;
            j++;
        }
        else{
            currdiff=arr[j+1]-arr[j];
            len=max(len,curr);
            curr=2;
            i=j;
            j++;
        }
    }
    len=max(len,curr);

    return len;
}

// divide and rule
int CImerge(int arr[],int l,int mid,int r){
    int ans=0;
    int n1=mid-l+1;
    int n2=r-mid;
    int a[n1];
    int b[n2];
    int c[n1+n2];

    for(int i=0;i<n1;i++){
        a[i]=arr[i+l];
    }
    for(int j=0;j<n2;j++){
        b[j]=arr[j+mid+1];
    }
    int i=0,j=0,k=l;
    int ct=0;
    while(i<n1 && j<n2){
        if(a[i]<b[j]){
            arr[k]=a[i];
            i++;
            k++;
        }
        else{
            ct+=j+1;
            arr[k]=b[j];
            j++;
            k++;
        }
    }
    while(i<n1){
        arr[k]=a[i];
        i++;
        k++;
    }
    while(j<n2){
        arr[k]=b[j];
        j++;
        k++;
    }
    return ct;
}
int CIhelper(int arr[],int l,int r){
    int ans=0;
    if(l<r){
        int mid=l+(r-l)/2;
        ans+=CIhelper(arr,l,mid);
        ans+=CIhelper(arr,mid+1,r);
        ans+=CImerge(arr,l,mid,r);
    }
    return ans;
}
int countInversion(int arr[],int n){
    return CIhelper(arr,0,n-1);
}

// mapping type
// Hashmap
// MEX
int MEX(int arr[],int n){
    int N=1e6+2;

    bool ct[N]={0};

    for(int i=0;i<n;i++){
        if(arr[i]<0){
            continue;
        }. n n n.
        ct[arr[i]]=true;
    }

    for(int i=0;i<N;i++){
        if(ct[i]==false){
            return i;
        }
    }
    return -1;
}

int main(){
    int arr[8]={3,5,6,9,1,2,7,8};
    cout<<countInversion(arr,8);

    // vector<int>x=RBD(arr,8);

    // for(int i=0;i<8;i++){
    //     cout<<x[i]<<" ";
    // }

}