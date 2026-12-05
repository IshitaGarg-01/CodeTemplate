#include<bits/stdc++.h>
using namespace std;

struct Node{
    Node* link[26];
    bool flag=false;

    bool iscontains(char c){
        return link[c-'a']!=NULL;
    }

    void put(char c,Node* n){
        link[c-'a']=n;
    }

    Node* get(char c){
        return link[c-'a'];
    }

    void setend(){
        flag=true;
    }

    bool isend(){
        return flag==true;
    }
};
class Trie{
    public:
    Node* root;

    Trie(){
        root = new Node();
    }

    void insert(string word){
        Node* curr = root;
        for(int i=0;i<word.length();i++){
            if(!curr->iscontains(word[i])){
                curr->put(word[i],new Node);      // create a new node with no values and link it to word[i]
            }
            curr = curr->get(word[i]);       // go to next node
        }
        curr->setend();
    }

    bool search(string word){
        Node* curr=root;
        for(int i=0;i<word.length();i++){
            if(!curr->iscontains(word[i])){
                return false;
            }
            curr=curr->get(word[i]);
        }
        return curr->isend();
    }

    bool startswith(string word){
        Node* curr=root;
        for(int i=0;i<word.length();i++){
            if(!curr->iscontains(word[i])){
                return false;
            }
            curr=curr->get(word[i]);
        }
        return true;
    }
};

int main(){

}