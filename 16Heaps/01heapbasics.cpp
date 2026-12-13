// /*

// heap is  complete binary tree, which is either a max heap or a min heap.


// every element has 2 childs 2n+1, and 2n+2;
// and parent --> (n-1)/2;

// To create a max heap, out of an array, we have to insert each element one by
// one, and maintain the heap property.
// how?
// insert the element at the last, then travese up the tree,
// and swap the element with its parent if it is greater than its parent.

// to delete
// swap the root with the last element, then delete the last element,
// then traverse down the tree, and swap the element with its greater child if
// it is smaller than its child.

// */

// #include<bits/stdc++.h>
// using namespace std;

// class maxheap{
//     public:
//     int arr[100000];
//     int it;
//     maxheap(){
//         it=-1;
//     }

//     inline int getpar(int it){
//         return (it-1)/2;
//     }
//     void push(int val){
//         it++;
//         arr[it]=val;
//         int curr=it;
//         while(curr!=0){
//             if(arr[getpar(curr)]<arr[curr]){
//                 swap(arr[curr],arr[getpar(curr)]);
//                 curr=getpar(curr);
//             }
//             else{
//                 break;
//             }
//         }
//     }
//     int pop(){
//         if(it==-1){
//             return -1;
//         }
//         int ans=arr[0];
//         swap(arr[0],arr[it]);
//         it--;
//         int curr=0;
//         while(curr<=it){
//             int maxchildidx;
//             if(2*curr+1>it){
//                 break;
//             }
//             else if(2*curr+1==it){
//                 maxchildidx=2*curr+1;
//             }
//             else if(arr[2*curr+1]>arr[2*curr+2]){
//                 maxchildidx=2*curr+1;
//             }
//             else{
//                 maxchildidx=2*curr+2;
//             }

//             if(arr[curr]<arr[maxchildidx]){
//                 swap(arr[curr],arr[maxchildidx]);
//                 curr=maxchildidx;
//             }
//             else{
//                 break;
//             }

//         }
//         return ans;
//     }
// };


// /*

// Now we have problem that it uses extra space for the array, and it is not efficient.

// We can actually covert an array into a heap in O(n) time without using extra space.
// this is called heapify.

// this is acheived by iterating the array backwards, and check if it is lesser than any of its childs,
// if it is, then swap it with the greater child, and continue the process.

// example:
// idx: 0 1 2 3 4 5 6 7 8 9
// arr: 1 2 3 4 5 6 7 8 9 10

// initial tree;

// 1
// 2 3
// 4 5 6 7
// 8 9 10

// 6 7 8 9 10 doesn't have any child.
// start with 5, 5 is lesser than 10 (its only child), so swap it with 10.

// tree becomes:

// 1
// 2 3
// 4 10 6 7
// 8 9 5

// end the loop, because 5 doesn't have any child now.

// start with 4, 4 is lesser than 8 and 9 (its childs), so swap it with the greater child, 9.

// tree becomes:

// 1
// 2 3
// 9 10 6 7
// 8 4 5

// end the loop, because 4 doesn't have any child now.

// start with 3, 3 is lesser than 6 and 7 (its childs), so swap it with the greater child, 7.

// tree becomes:

// 1
// 2 7
// 9 10 6 3
// 8 4 5

// end the loop, because 3 doesn't have any child now.

// start with 2, 2 is lesser than 9 and 10 (its childs), so swap it with the greater child, 10.

// tree becomes:

// 1
// 10 7
// 9 2 6 3
// 8 4 5

// then 2 is lesser than 5, so swap it with 5.

// tree becomes:

// 1
// 10 7
// 9 5 6 3
// 8 4 2

// end the loop, because 2 doesn't have any child now.

// start with 1, 1 is lesser than 10 and 7 (its childs), so swap it with the greater child, 10.

// tree becomes:

// 10
// 1 7
// 9 5 6 3
// 8 4 2

// then 1 is lesser than 9 and 5, so swap it with the greater child, 9.

// tree becomes:

// 10
// 9 7
// 1 5 6 3
// 8 4 2

// then 1 is lesser than 8 and 4, so swap it with the greater child, 8.

// tree becomes:

// 10
// 9 7
// 8 5 6 3
// 1 4 2

// 10 9 7 8 5 6 3 1 4 2

// end the loop, because 1 doesn't have any child now.

// if you check the tree, you will see that it is a max heap.


//       10
//     /   \
//    9      7
//   /  \   / \
//  8    5  6  3
// / \   /
// 1  4  2

// */

// void heapify(int arr[],int n){
//     for(int i=n-1;i>=0;i--){
//         int curr=i;
//         while(curr<n){
//             int maxchildidx;
//             if(2*curr+1>=n){
//                 break;
//             }
//             else if(2*curr+1==n-1){
//                 maxchildidx=2*curr+1;
//             }
//             else if(arr[2*curr+1]>arr[2*curr+2]){
//                 maxchildidx=2*curr+1;
//             }
//             else{
//                 maxchildidx=2*curr+2;
//             }
//             if(arr[curr]<arr[maxchildidx]){
//                 swap(arr[curr],arr[maxchildidx]);
//                 curr=maxchildidx;
//             }
//             else{
//                 break;
//             }
//         }
//     }
// }

// int main(){
//     int arr[]={1,2,3,4,5,6,7,8,9,10};
//     int n=sizeof(arr)/sizeof(arr[0]);
//     heapify(arr,n);
//     for(int i=0;i<n;i++){
//         cout<<arr[i]<<" ";
//     }
//     cout<<endl;
//     return 0;
// }


#include <bits/stdc++.h>
using namespace std;

class MaxHeap {
    vector<int> arr;

public:

    // 1. Insert an element
    void insert(int val) {
        arr.push_back(val);

        int i = arr.size() - 1;

        // Heapify up
        while (i > 0) {
            int parent = (i - 1) / 2;

            if (arr[parent] < arr[i]) {
                swap(arr[parent], arr[i]);
                i = parent;
            }
            else {
                break;
            }
        }
    }

    // 2. Return maximum element
    int getMax() {
        if (arr.empty()) {
            return -1;
        }

        return arr[0];
    }

    // 3. Delete and return maximum element
    int extractMax() {
        if (arr.empty()) {
            return -1;
        }

        int ans = arr[0];

        // Move last element to root
        arr[0] = arr.back();
        arr.pop_back();

        // Heapify down
        int i = 0;
        int n = arr.size();

        while (true) {
            int largest = i;

            int left = 2 * i + 1;
            int right = 2 * i + 2;

            if (left < n && arr[left] > arr[largest]) {
                largest = left;
            }

            if (right < n && arr[right] > arr[largest]) {
                largest = right;
            }

            if (largest == i) {
                break;
            }

            swap(arr[i], arr[largest]);
            i = largest;
        }

        return ans;
    }

    // 4. Build heap from an existing array
    void buildHeap(vector<int>& nums) {
        arr = nums;

        int n = arr.size();

        // Start from last non-leaf node becuase leaf nodes are already sorted, and we don't need to heapify them.
        for (int i = n / 2 - 1; i >= 0; i--) {
            heapifyDown(i);
        }
    }

    // Helper function for heapify down
    void heapifyDown(int i) {
        int n = arr.size();

        while (true) {
            int largest = i;

            int left = 2 * i + 1;
            int right = 2 * i + 2;

            if (left < n && arr[left] > arr[largest]) {
                largest = left;
            }

            if (right < n && arr[right] > arr[largest]) {
                largest = right;
            }

            if (largest == i) {
                break;
            }

            swap(arr[i], arr[largest]);
            i = largest;
        }
    }

    // 5. Return heap size
    int size() {
        return arr.size();
    }

    // 6. Check if heap is empty
    bool empty() {
        return arr.empty();
    }

    // 7. Print heap array
    void print() {
        for (int x : arr) {
            cout << x << " ";
        }
        cout << endl;
    }
};

int main() {
    MaxHeap h;

    h.insert(50);
    h.insert(30);
    h.insert(40);
    h.insert(60);
    h.insert(20);

    h.print();

    cout << "Maximum: " << h.getMax() << endl;

    cout << "Removed: " << h.extractMax() << endl;

    h.print();

    return 0;
}


// MINHEAP

#include <bits/stdc++.h>
using namespace std;

class MinHeap {
    vector<int> arr;

public:

    // 1. Insert an element
    void insert(int val) {
        arr.push_back(val);

        int i = arr.size() - 1;

        // Heapify up
        while (i > 0) {
            int parent = (i - 1) / 2;

            if (arr[parent] > arr[i]) {
                swap(arr[parent], arr[i]);
                i = parent;
            }
            else {
                break;
            }
        }
    }

    // 2. Return minimum element
    int getMin() {
        if (arr.empty()) {
            return -1;
        }

        return arr[0];
    }

    // 3. Delete and return minimum element
    int extractMin() {
        if (arr.empty()) {
            return -1;
        }

        int ans = arr[0];

        // Move last element to root
        arr[0] = arr.back();
        arr.pop_back();

        // Heapify down
        int i = 0;
        int n = arr.size();

        while (true) {
            int smallest = i;

            int left = 2 * i + 1;
            int right = 2 * i + 2;

            if (left < n && arr[left] < arr[smallest]) {
                smallest = left;
            }

            if (right < n && arr[right] < arr[smallest]) {
                smallest = right;
            }

            if (smallest == i) {
                break;
            }

            swap(arr[i], arr[smallest]);
            i = smallest;
        }

        return ans;
    }

    // 4. Build heap from an existing array
    void buildHeap(vector<int>& nums) {
        arr = nums;

        int n = arr.size();

        // Start from last non-leaf node
        for (int i = n / 2 - 1; i >= 0; i--) {
            heapifyDown(i);
        }
    }

    // Helper function for heapify down
    void heapifyDown(int i) {
        int n = arr.size();

        while (true) {
            int smallest = i;

            int left = 2 * i + 1;
            int right = 2 * i + 2;

            if (left < n && arr[left] < arr[smallest]) {
                smallest = left;
            }

            if (right < n && arr[right] < arr[smallest]) {
                smallest = right;
            }

            if (smallest == i) {
                break;
            }

            swap(arr[i], arr[smallest]);
            i = smallest;
        }
    }

    // 5. Return heap size
    int size() {
        return arr.size();
    }

    // 6. Check if heap is empty
    bool empty() {
        return arr.empty();
    }

    // 7. Print heap array
    void print() {
        for (int x : arr) {
            cout << x << " ";
        }
        cout << endl;
    }
};

int main() {
    MinHeap h;

    h.insert(50);
    h.insert(30);
    h.insert(40);
    h.insert(60);
    h.insert(20);

    h.print();

    cout << "Minimum: " << h.getMin() << endl;

    cout << "Removed: " << h.extractMin() << endl;

    h.print();

    return 0;
}
