#include<bits/stdc++.h>
using namespace std;

int main(){
    int a=10;
    int *p=&a;       // &a is the address of a, and p is a pointer to a.
    cout<<*p<<endl;

    // &a is also called reference.
    int &b=a;
    cout<<b<<endl;


    // Array pointers
    int arr[5]={1,2,3,4,5};
    int *p2=arr;
    for(int i=0;i<5;i++){
        cout<<*(p2+i)<<endl;   // p2+i is the address of the i-th element of the array. here +1 depends on the type of the pointer. if it is int, then +1 is 4 bytes, if it is char, then +1 is 1 byte. (internally it is handled)
    }

    // string pointers
    string s="hello";
    string *p3=s; // because strings are just arrays with last element being \0, so we can use pointer to string to access the string.

    // pointer to pointer
    int **p4=&p2;
    cout<<**p4<<endl; // **p4 is the value of the pointer to the pointer.

    // void pointers
    void *p5= &a; // void pointer is a pointer that can point to any type of data.
    cout<<p5<<endl; // void pointer is not dereferencable, so we cannot access the value of the pointer.

    // null pointer
    int *p7=NULL or 0 or nullptr; // null pointer is a pointer that does not point to any memory location.
    //problem with NULL vs nullptr:
    // NULL is a macro defined as 0 in c++, so it is an integer. (#define NULL (void*)0)
    // nullptr is a type safe pointer, convertible to any pointer type.

    // pointer to function
    int (*p6)(int,int)=add;
    cout<<p6(1,2)<<endl; // p6 is a pointer to a function that takes two ints and returns an int.

    // this pointer
    // this pointer is a pointer that points to the object itself.
    // it is used to access the members of the object from within the member functions.
    // it is a hidden pointer that is passed to the member functions automatically.

    // dangling pointer
    // dangling pointer is a pointer that points to a memory location that is no longer valid.
    free(p7); // free is used to deallocate the memory allocated to the pointer.
    p7=nullptr; // set the pointer to NULL to avoid dangling pointer.



    // Constant pointers
    // Constant pointers are pointers that cannot be reassigned, and they will point to the same memory location.
    int * const p8=&a;
    *p8=20; // allowed
    p8=&b; // not allowed

    // Pointer to constant
    // Pointer to constant are pointers that can point to a constant variable, but they cannot be used to change the value of the constant variable.
    const int *p9=&a;
    *p9=20; // not allowed
    p9=&b; // allowed

    // Constant pointer to constant
    // Constant pointer to constant are pointers that can point to a constant variable, and they cannot be used to change the value of the constant variable.
    const int * const p10=&a;
    *p10=20; // not allowed
    p10=&b; // not allowed

    return 0;
}

/*

Reference:
    alternate name to same memory location.
    works as pointers, but
        references must be initialized at the time of declaration.
        references cannot be null.
        references cannot be reinitialized.

    difference between reference and pointer:
        Reassigning is not allowed in reference, but in pointer it is allowed.
        Reference doesnot have address, but pointer does.
        NULL is not allowed in reference, but it is allowed in pointer.
        Reference refers to variable, but pointer stores the address of the variable.
        Referenced value accessed normally, but pointer value accessed using * operator. (dereferencing)
*/