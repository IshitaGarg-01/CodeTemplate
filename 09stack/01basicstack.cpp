#include <bits/stdc++.h>
const int M=1e9+7;
#define ll long long
using namespace std;

#define N 1e6
class Stack{
    int* arr;
    int top;

    public:
        Stack(){
            arr = new int[N];
            top = -1;
        }

        void push(int x){
            if(top == N-1){
                cout<<"Stack Overflow"<<endl;
                return;
            }

            top++;
            arr[top] = x;
        }

        void pop(){
            if(top == -1){
                cout<<"No value to pop"<<endl;
                return;
            }
            top--;
        }

        int Top(){
            if(top == -1){
                cout<<"No element in stack"<<endl;
                return -1;
            }

            return arr[top];
        }

        bool empty(){
            return top == -1;
        }
};

void reverseSentence(string s){
    stack<string>st;
    stack<string>st;
    string words="";
    for(int i=0;i<s.size();i++)
    {
        if(s[i]!=' ')
            words=words+s[i];
        else{
            st.push(words);
            words="";
        }
    }
    st.push(words);
    while(!st.empty()){
        cout<<st.top()<<endl;
        st.pop();
    }
}

void stack_reverse(stack<int>st){
    if(st.empty()==true)
        return ;
    int temp=st.top();
    st.pop();
    stack_reverse(st);
    insertAtBottom(st,temp);
}
void insertAtBottom(stack<int>st, int x){
    if(st.empty()==true)
    {
      st.push(x);
      return;
    }
    int temp=st.top();
    st.pop();
    insertAtBottom(st,x);
    st.push(temp);
}


// infix = 4*2+3
// prefix = +*423
// postfix = 42*3+


/*  go from last element and if a operator comes
    do the operation to the top most values of the stack
*/
int prefixEvaluation (string s) {
    stack<int>st;
    for (int i=s.length()-1;i>=0;i--){
        if(s[i]>='0' && s[i]<='9') {
            st.push (s[i]-'0');
        }
        else {
            int op1=st.top();
            st.pop();
            int op2=st.top();
            st.pop();

            switch (s[i]){
            case '+':
                st.push(op1+op2);
                break;
            case '-':
                st.push(op1-op2);
                break;
            case '*':
                st.push(op1*op2);
                break;
            case '/':
                st.push(op1/op2);
                break;
            }
        }
    }
    return st.top();
}

/*
 go from start element and if a operator comes
 do the operation to the top most values of the stack
*/ 
int postfixEvaluation (string s){
    stack<int>st;
    for (int i=0;i<s.length();i++){
        if(s[i]>='0' && s[i]<='9') {
            st.push (s[i]-'0');
        }
        else {
            int op1=st.top();
            st.pop();
            int op2=st.top();
            st.pop();

            switch (s[i]){
            case '+':
                st.push(op1+op2);
                break;
            case '-':
                st.push(op1-op2);
                break;
            case '*':
                st.push(op1*op2);
                break;
            case '/':
                st.push(op1/op2);
                break;
            }
        }
    }
    return st.top();
}


/*
    if it is a variable print it
    if it is "(" push it into the stack
    if it is ")" print by poping till ')' is found
    else pop and print till a operator with less precedence is found and push it into the stack

    at last empty the stack and print it out
*/
int prec ( char c ) {
    if (c=='^') {
        return 3 ;
    }
    else if (c=='*'||c=='/'){
        return 2 ;
    }
    else if (c=='+'||c=='-'){
        return 1 ;
    }
    else
        return -1 ;
}
string infixToPostfix(string s){
    stack<char>st;
    string res;
    for(int i=0;i<s.length();i++){
        if((s[i]>='a'&&s[i]<='z')||(s[i]>='A'&&s[i]<='Z')){
            res+=s[i];
        }
        else if (s[i]=='('){
            st.push(s[i]);
        }
        else if (s[i]==')'){
            while(!st.empty()&&st.top()!='('){
                res+=st.top();
                st.pop();
            }
            if(!st.empty()){
                st.pop();
            }
        }
        else{
            while (!st.empty()&&prec(st.top())>prec(s[i])){
                res+=st.top();
                st.pop();
            }
            st.push(s[i]);
        }
    }
    while(!st.empty()){
        res+=st.top();
        st.top();
    }
    return res;
}

/*
    start from the behind 
    and make closing braket to opening and openning bracket to closing in the postfix code
    at last reverse the printed result
*/
string infixToPrefix(string s){
    stack<char>st;
    string res;
    for(int i=s.length()-1;i>=0;i--){
        if((s[i]>='a'&&s[i]<='z')||(s[i]>='A'&&s[i]<='Z')){
            res+=s[i];
        }
        else if (s[i]==')'){
            st.push(s[i]);
        }
        else if (s[i]=='('){
            while(!st.empty()&&st.top()!=')'){
                res+=st.top();
                st.pop();
            }
            if(!st.empty()){
                st.pop();
            }
        }
        else{
            while (!st.empty()&&prec(st.top())>=prec(s[i])){
                res+=st.top();
                st.pop();
            }
            st.push(s[i]);
        }
    }
    while(!st.empty()){
        res+=st.top();
        st.top();
    }
    reverse(res.begin(),res.end());
    return res;
}

bool balancedParanthesis(string s){
    stack<char>st;
    for(int i=0;i<s.length();i++){
        if(s[i]=='('||s[i]=='{'||s[i]=='['){
            st.push(s[i]);
        }
        else if(s[i]==')'){
            if(st.top()=='('){
                st.pop();
            }
            else{
                return 0;
            }
        }
        else if(s[i]=='}'){
            if(st.top()=='{'){
                st.pop();
            }
            else{
                return 0;
            }
        }
        else{
            if(st.top()=='['){
                st.pop();
            }
            else{
                return 0;
            }
        }
    }
    if(st.empty())
        return 1;
    return 0;
}

int main(){
    
    return 0;
}