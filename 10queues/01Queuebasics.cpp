
#include<bits/stdc++.h>
using namespace std;

#define N 1e6
class que{
    int front,back,*a;
    public:
        que(){
            front=-1;
            back=-1;
            a=new int[N];
        }
        void push(int ele){
            if(back==N-1){
                cout<<"queue overflowed "<<endl;
            }
            else{
                back++;
                a[back]=ele;
            }
            if(front==-1){
                front++;
            }
        }

        void pop(){
            if(front==-1 || front>back){
                cout<<"no elements "<<endl;
            }
            else{
                front++;
            }
        }

        void show(){
            if(front==-1 || front>back){
               cout<<"queue is empty "<<endl;
            }
            else{
                for(int i=front;i<=back;i++){
                    cout<<a[i]<<"\t";
                }
            }
        }
};


class node{
    public:
    int data;
    node *next;

    node(int val){
        data=val;
        next=NULL;
    }
};

class queue_withLL{
    node * front;
    node * back;

    public:
        queue_withLL(){
            front=NULL;
            back=NULL;
        }
        void push(int ele){
            node *n=new node(ele);
            if(front==NULL){
                back=n;
                front=n;
                return;
            }
            back->next=n;
            back=n;
            return;
        }
        void pop(){
            if(front==NULL){
                cout<<"queue empty"<<endl;
                return;
            }

            node *todelete=front;
            front=front->next;
            delete todelete;
        }
        int getfront(){
            if(front==NULL){
                cout<<"queue empty"<<endl;
                return -1;
            }
            return front->data;
        }
        bool empty(){
            if(front==NULL){
                return 1;
            }
            return 0;
        }
};

class queue_withstack{
    stack<int>s1;
    stack<int>s2;
    public:
        void push(int x){
            s1.push(x);
        }
        int pop(){
            if(s1.empty()&&s2.empty()){
                cout<<"Queue empty\n";
                return -1;
            }
            if(s2.empty()){
                while(!s1.empty()){
                    s2.push(s1.top());
                    s1.pop();
                }
            }
            int topval=s2.top();
            s2.pop();
            return topval;
        }
        bool empty(){
            if(s1.empty()&&s2.empty()){
                return 1;
            }
            return 0;
        }
};

// use recursion
class queue_with1stack{
    stack<int>s1;
    public:
        void push(int x){
            s1.push(x);
        }
        int pop_recursive(){
            if(s1.empty()){
                cout<<"Queue empty\n";
                return -1;
            }
            int x=s1.top();
            s1.pop();
            if(s1.empty()){
                return x;
            }
            int item=pop_recursive();
            s1.push(x);
            return item;
        }
        bool empty(){
            if(s1.empty()){
                return 1;
            }
            return 0;
        }
};

int main(){

    return 0;
}