#include<bits/stdc++.h>
using namespace std;

bool getbit(int n,int k){
    return (n&(1<<k))!=0;
}

int setbit(int n,int k){
    return n|(1<<k);
}

int clearbit(int n,int k){
    return n&(~(1<<k));
}

int updatebit(int n,int k,int val){
    int mask=~(1<<k);
    n=n&mask;
    return (n|(val<<k));
}

bool checkpowerof2(int n){
    return n && !(n&(n-1));
}

int noofones(int n){
    int ct=0;
    while(n){
        n=n&(n-1);
        ct++;
    }
    return ct;
}

void subsets(int arr[],int n){
    for(int i=0;i<(1<<n);i++){
        for(int j=0;j<n;j++){
            if(i&(1<<j)){
                cout<<arr[j]<<" ";
            }
        }
        cout<<endl;
    }
}

// Given numbers in pairs except 1, xorsum will remain the unique number.
int unique(int arr[],int n){
    int xorsum=0;
    for(int i=0;i<n;i++){
        xorsum=xorsum^(arr[i]);
    }
    return xorsum;
}

// Given numbers in pairs except 2, find the unique numbers.
// find xorsum, that will include both numbers, then find  the rightmost set bit in xorsum, given that bit, if you only take the numbers with that bit set, then you will get one of the unique numbers because every number will have that pair except one of the unique numbers that doesn't, then xor it with xorsum to get the other unique number.
int unique2(int arr[],int n){
    int xorsum=0;
    for(int i=0;i<n;i++){
        xorsum=xorsum^(arr[i]);
    }
    int tempxor=xorsum;
    int setbit=0;
    int pos=0;
    while(setbit!=1){
        setbit=xorsum&1;
        pos++;
        xorsum=xorsum>>1;
    }

    int newxor=0;
    for(int i=0;i<n;i++){
        if(getbit(arr[i],pos-1)){
            newxor^=arr[i];
        }
    }
    cout<<newxor<<endl;
    cout<<(newxor^tempxor)<<endl;
}

// Given numbers in triplets except 1, find the unique number.
// Get count of set bits in each position, if count%3!=0, then that bit is set in the unique number.
int unique3(int arr[],int n){
    int result=0;
    for(int i=0;i<64;i++){
        int sum=0;
        for(int j=0;j<n;j++){
            if(getbit(arr[j],i)){
                sum++;
            }
        }
        if(sum%3!=0){
            result=setbit(result,i);
        }
    }
    return result;
}
int main(){

}