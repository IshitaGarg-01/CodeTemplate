/*

Huffman Coding is a lossless data compression algorithm.

implementation:

1. Create a frequency table of the characters in the string.
2. Create a priority queue of the characters based on their frequency.
3. Create a Huffman tree by merging the two lowest frequency characters until there is only one node left. (min heap)
4. Assign codes to the characters by traversing the Huffman tree.
5. Encode the string using the Huffman codes.
6. Decode the string using the Huffman codes.

*/
// Class to represent Huffman tree node
#include<bits/stdc++.h>
using namespace std;

class Node {
public:
    // frequency
    int data;

    // smallest original index in subtree
    int index;

    // smallest original index in subtree
    Node *left, *right;

    // Leaf node
    Node(int d, int i) {
        data = d;
        index = i;
        left = right = nullptr;
    }

    // Internal node
    Node(Node* l, Node* r) {
        data = l->data + r->data;

        // important for tie-break
        index = min(l->index, r->index);
        left = l;
        right = r;
    }
};

// Custom min heap for Node class
class Compare {
public:
    bool operator() (Node* a, Node* b) {
        // smaller freq first
        if (a->data != b->data)
            return a->data > b->data;
        // when freq are equal
        return a->index > b->index;
    }
};

// Function to traverse tree in preorder
// manner and push the Huffman representation
// of each character.
void preOrder(Node* root, vector<pair<string,int>> &ans, string curr) {
    if (root == nullptr) return;

    // Leaf node represents a character.
    if (root->left == nullptr && root->right == nullptr) {
        // single character case
        if (curr == "") curr = "0";
        ans.push_back({curr, root->index});
        return;
    }

    preOrder(root->left, ans, curr + '0');
    preOrder(root->right, ans, curr + '1');
}

vector<pair<string,int>> huffmanCodes(string &s, vector<int> freq) {

    int n = s.length();

    // Min heap for Node class.
    priority_queue<Node*, vector<Node*>, Compare> pq;
    for (int i = 0; i < n; i++) {
        // include index
        Node* tmp = new Node(freq[i], i);
        pq.push(tmp);
    }

    // single character
    if (n == 1)
        return {{"0", 0}};

    // Construct Huffman tree.
    while (pq.size() >= 2) {

        // Left node
        Node* l = pq.top();
        pq.pop();

        // Right node
        Node* r = pq.top();
        pq.pop();

        // internal node with freq + index
        Node* newNode = new Node(l, r);
        pq.push(newNode);
    }

    Node* root = pq.top();
    vector<pair<string,int>> ans;
    preOrder(root, ans, "");
    return ans;
}


int main(){
    string s="abcdef";
    vector<int> freq={5,9,12,13,16,45};
    vector<pair<string,int>> ans = huffmanCodes(s, freq);

    int n=ans.size();
    for(int i=0;i<n;i++){
        cout<<i<<" "<<ans[i].first<<" "<<s[ans[i].second]<<endl;
    }
    return 0;
}


/*

5,9,12,13,16,45




             100
             / \
           /    55
         /    /    \
       /    /      30
     /    /       /  \
   /    25       14   \
 /     /  \     /  \   \
45    12  13   5    9   16

*/