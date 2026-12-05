"""

fenwick tree is a data structure that allows us to efficiently update elements and compute prefix sums in a dynamic array.

Derivation:

We can represent the array as a tree, where each node contains the sum of the elements in the subarray represented by the node.

The tree is represented as an array, where the parent of the node at index i is at index i + (i & (-i)).

The tree is represented as an array, where the parent of the node at index i is at index i - (i & (-i)).

how?

for example:

given array:

1 2 3 4 5 6 7 8 9 10

tree:

1 3 3 10 5 11 7 36 9 19 10

"""

class FenwickTree{
private:
    vector<int>bit;
    int n;
public:
    FenwickTree(int n){
        this->n=n;
        bit.resize(n+1,0);
    }
    void update(int idx, int val){
        while(idx<=n){
            bit[idx]+=val;
            idx=idx + (idx & (-idx));
        }
    }
    int query(int idx){
        int sum=0;
        while(idx>0){
            sum+=bit[idx];
            idx=idx - (idx & (-idx));
        }
        return sum;
    }
};