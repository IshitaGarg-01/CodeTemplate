#include<bits/stdc++.h>
using namespace std;

// making push expensive
class stk{
    int N;
    queue<int>q1;
    queue<int>q2;
    stk(){
        N=0;
    }
    void push(int val){
        q2.push(val);
        while(!q1.empty()){
            q2.push(q1.front());
            q1.pop();
        }
        swap(q1,q2);
    }
    void pop(){
        if(q1.empty()){
            return;
        }
        q1.pop();
    }
    int top(){
        if(q1.empty()){
            return -1;
        }
        q1.front();
    }
    bool empty(){
        if(q1.empty()){
            return 1;
        }
        return 0;
    }
};

//making pop expensive
class stk1{
    int N;
    queue<int>q1;
    queue<int>q2;
    stk1(){
        N=0;
    }
    void push(int val){
        q1.push(val);
    }
    void pop(){
        if(q1.empty()){
            return;
        }
        while(q1.size()>1){
            q2.push(q1.front());
            q1.pop();
        }
        q1.pop();
        swap(q1,q2);
    }
    int top(){
        if(q1.empty()){
            return -1;
        }
        while(q1.size()>1){
            q2.push(q1.front());
            q1.pop();
        }
        int ans=q1.front();
        q2.push(q1.front());
        q1.pop();
        swap(q1,q2);
        return ans;
    }
    bool empty(){
        if(q1.empty()){
            return 1;
        }
        return 0;
    }
};
int main(){

}