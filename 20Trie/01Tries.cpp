#include<bits/stdc++.h>
const int MO = 1e9 + 7;
#define ll long long int
#define vll vector<ll>
#define all(x) (x).begin(), (x).end()
using namespace std;

class Node{
private:
    Node* child[26];
    bool flag;
    
public:
    Node(){
        for(int i=0;i<26;i++){
            child[i]=NULL;
        }
        flag=0;
    }
    bool isContains(char c){
        return (child[c-'a']!=NULL);
    }
    void create(char c){
        child[c-'a']=new Node();
    }
    Node* next(char c){
        return child[c-'a'];
    }
    
    void setEnd(){
        flag=1;
    }
    bool isEnd(){
        return (flag==1);
    }
};



class Trie {
private:
    Node* root; 
public:
    Trie() {
        root=new Node();
    }
    
    void insert(string word) {
        Node* curr=root;
        int n=word.length();
        for(int i=0;i<n;i++){
            if(!curr->isContains(word[i])){
                curr->create(word[i]);
            }
            curr=curr->next(word[i]);
        }
        curr->setEnd();
    }
    
    bool search(string word) {
        Node* curr=root;
        int n=word.length();
        for(int i=0;i<n;i++){
            if(!curr->isContains(word[i])){
                return false;
            }
            curr=curr->next(word[i]);
        }
        if(curr->isEnd()){
            return true;
        }
        return false;
    }
    
    bool startsWith(string prefix) {
        Node* curr=root;
        int n=prefix.length();
        for(int i=0;i<n;i++){
            if(!curr->isContains(prefix[i])){
                return false;
            }
            curr=curr->next(prefix[i]);
        }
        return true;
    }
};



// struct Node {
//   Node * links[2];
 
//   bool containsKey(int ind) {
//     return (links[ind] != NULL);
//   }
//   Node * get(int ind) {
//     return links[ind];
//   }
//   void put(int ind, Node * node) {
//     links[ind] = node;
//   }
// };
// class Trie {
//   private: Node * root;
//   public:
//     Trie() {
//       root = new Node();
//     }
 
//   public:
//     void insert(int num) {
//       Node * node = root;
//       // cout << num << endl; 
//       for (int i = 31; i >= 0; i--) {
//         int bit = (num >> i) & 1;
//         if (!node -> containsKey(bit)) {
//           node -> put(bit, new Node());
//         }
//         node = node -> get(bit);
//       }
//     }
//   public:
//     int findMax(int num) {
//       Node * node = root;
//       int maxNum = 0;
//       for (int i = 31; i >= 0; i--) {
//         int bit = (num >> i) & 1;
//         if (node -> containsKey(!bit)) {
//           maxNum = maxNum | (1 << i);
//           node = node -> get(!bit);
//         } else {
//           node = node -> get(bit);
//         }
//       }
//       return maxNum;
//     }
// };
// int maxXOR(int n, int m, vector < int > & arr1, vector < int > & arr2) {
//   Trie trie;
//   for (int i = 0; i < n; i++) {
//     trie.insert(arr1[i]);
//   }
//   int maxi = 0;
//   for (int i = 0; i < m; i++) {
//     maxi = max(maxi, trie.findMax(arr2[i]));
//   }
//   return maxi;
// }


int main(){
    Trie* obj = new Trie();

    string word="apple";
    obj->insert(word);
    bool param_2 = obj->search(word);
    
    string prefix="app";
    bool param_3 = obj->startsWith(prefix);
}