#include<bits/stdc++.h>     // preprocessor directive and header file (preprocessor directive is used to include the header file in source code, header file is a file with extension .h that contains declarations of functions and classes which are used in the source code)
using namespace std;        // namespace (a namespace is a collection of identifiers (type definitions) (names) that are used to organize code into logical groups)

int main(){                 // main function (type is int, return type is int because we are returning 0 to let operating system know that the program has executed successfully)
    int a;                  // declaration of a variable
    cin>>a;                 // input a value to a

    if(a>5000){
        if(a>10000){
            cout<<"ambani"<<endl;
        }
        else{
            cout<<"ameeri"<<endl;
        }
    }
    else if(a>2000 && a<=5000){
        cout<<"chal jayegi"<<endl;
    }
    else{
        cout<<"bhag gareeb"<<endl;
    }

    for(int i=0;i<10;i++){
        cout<<i<<" sher"<<endl;
    }
    int i=10;
    while(i>0){
        cout<<i<<" lomdi"<<endl;
        i--;
    }
    do{
        cout<<i<<" chuhiya"<<endl;
    }while(i<10);


    return 0; // return 0 to let operating system know that the program has executed successfully
}

/*
    Compiled language, compiled at compile time, converts source code to machine code, then executed. (other type is interpreted language, like python)
    No garbage collection in c++ like java, python.
    No dynamic typing like python, java.
*/

/*
    variables are used to store data in memory.
    variable types:
        local variables: declared inside a function, only accessible within that function.
        global variables: declared outside a function, accessible throughout the program. If local variable is declared with the same name as global variable, the local variable will be used. but global variable can also be accessed using scope resolution operator ::.
        class variables: declared inside a class, accessible throughout the class.
        instance variables: declared inside a class, accessible throughout the instance (object) of the class.
        static variables: declared inside a class, accessible throughout the class, shared by all instances of the class.
        const variables: cannot be changed after initialization. (don't confuse with literals like 20, 10.0 etc)

    difference between const and #define:
        const are immutable variables, while #define are macros with irreplacable values.
        const is a compile time constant, while #define is a preprocessor directive.
        const is type safe, while #define is not.
*/


// loop hole in constants using pointers
void changeConstantVariableValue(const int &p){
    int *ptr = &p;
    *ptr = 20; // this is allowed because we are changing the value of the pointer, not the value of the constant variable. (loop hole)
}

/*
Functions:
    pass by value and pass by reference.
    Arrays are passed by reference. (becuase it actually passes the pointer to the first element of the array)
    C++ overloads the function by checking the number of arguments and the type of arguments.
    Types:
        friend function: a function that is not a member of a class, but has access to the private and protected members of a class.
        static function: a function that is a member of a class, but is not associated with any object of the class. (can be called without creating an object of the class)
        inline function: Compiler replaces the function call with the function body. (used for small functions)
        virtual function: a function that is declared in the base class and is overridden in the derived class. (used for runtime polymorphism). (virtual destructor is used to prevent memory leak, as it make sure that the destructor of the derived class is called when an object of the derived class is destroyed) (late binding)
        pure virtual function: a function that is declared in the base class and muste be implemented in the derived class, signified by =0. (this is used to create abstract classes)
        constructor: a function that is called when an object of the class is created. (used to initialize the object)
        destructor: a function that is called when an object of the class is destroyed. (used to deallocate the object)
        copy constructor: a constructor that is used to copy the values of one object to another (deep copy). (used to initialize an object with the values of another object)
            MyClass(const MyClass &other) {
                // Copy logic here
            }
            MyClass t1(t2); // copy constructor is called
        copy assignment operator: an operator that is used to copy the values of one object to another. (used to assign the values of one object to another)
            MyClass& operator=(const MyClass &other) {
                // Copy logic here
                return *this;
            }
            t1 = t2; // copy assignment operator is called

        lambda functions: a function that is defined without a name. (used for small functions)
            auto lambda = [](int x, int y) -> int {
                return x + y;
            };
            lambda(1, 2); // lambda function is called
*/