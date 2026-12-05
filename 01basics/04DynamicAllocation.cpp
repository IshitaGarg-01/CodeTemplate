#include<bits/stdc++.h>
using namespace std;

int main(){
    int a=10; // stored in stack
    int *p=new int();   // new int() is the memory allocated in heap, and variable p is stored in stack pointing to heap memory location.

    *p=10;
    delete(p);    // deallocating of heap

    // p is now dangling pointer.

    // reuse of p
    p=new int[4];

    delete[]p;


    p=nullptr; // deallocation of p in stack. (removes dangling pointer)

    // We must always delete the pointer after using it. otherwise it will fill up the memory and desktop tasks fails to run, causes memory leak.
}