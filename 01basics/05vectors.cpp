/*
vectors are dynamic arrays, they can grow and shrink in size

vectors increase their capacity binary exponentially times when they are full.
for example:
initial capacity: 1
after 1 push_back: 2
after 2 push_back: 4

Implement vector class with the following functions:
push_back(int val)
pop_back()
get_size()
get_at(int index)
get_front()
get_back()
clear()
resize(int new_size)
shrink_to_fit()
empty()
reserve(int new_capacity)
capacity()

*/
#include<bits/stdc++.h>
using namespace std;

class MyVector {
private:
    int *arr;
    int _size;
    int _capacity;

    void expand() {
        int new_capacity = _capacity * 2;
        int *new_arr = new int[new_capacity];
        for (int i = 0; i < _size; i++) {
            new_arr[i] = arr[i];
        }
        delete[] arr;
        arr = new_arr;
        _capacity = new_capacity;
    }

public:
    MyVector() {
        arr = new int[1];
        _size = 0;
        _capacity = 1;
    }

    MyVector(int initial_capacity) {
        arr = new int[initial_capacity];
        _size = 0;
        _capacity = initial_capacity;
    }

    ~MyVector() {
        delete[] arr;
    }

    void push_back(int val) {
        if (_size == _capacity) {
            expand();
        }
        arr[_size] = val;
        _size++;
    }

    void pop_back() {
        if (_size > 0) {
            _size--;
        }
    }

    int get_size() {
        return _size;
    }

    int get_at(int index) {
        if (index < 0 || index >= _size) {
            throw out_of_range("Index out of bounds");
        }
        return arr[index];
    }

    int get_front() {
        if (_size == 0) {
            throw out_of_range("Vector is empty");
        }
        return arr[0];
    }

    int get_back() {
        if (_size == 0) {
            throw out_of_range("Vector is empty");
        }
        return arr[_size - 1];
    }

    void clear() {
        _size = 0;
    }

    void resize(int new_size) {
        if (new_size > _capacity) {
            reserve(new_size);
        }
        if (new_size > _size) {
            for (int i = _size; i < new_size; i++) {
                arr[i] = 0;
            }
        }
        _size = new_size;
    }

    void shrink_to_fit() {
        if (_size < _capacity) {
            int *new_arr = new int[_size];
            for (int i = 0; i < _size; i++) {
                new_arr[i] = arr[i];
            }
            delete[] arr;
            arr = new_arr;
            _capacity = _size;
        }
    }

    bool empty() {
        return _size == 0;
    }

    void reserve(int new_capacity) {
        if (new_capacity > _capacity) {
            int *new_arr = new int[new_capacity];
            for (int i = 0; i < _size; i++) {
                new_arr[i] = arr[i];
            }
            delete[] arr;
            arr = new_arr;
            _capacity = new_capacity;
        }
    }

    int capacity() {
        return _capacity;
    }

    int& operator[](int index) {
        return arr[index];
    }
};

int main() {
    MyVector v;

    cout << "=== Push Back ===" << endl;
    v.push_back(1);
    v.push_back(2);
    v.push_back(3);
    cout << "Size: " << v.get_size() << endl;
    cout << "Capacity: " << v.capacity() << endl;

    cout << "\n=== Access ===" << endl;
    cout << "At index 0: " << v.get_at(0) << endl;
    cout << "Front: " << v.get_front() << endl;
    cout << "Back: " << v.get_back() << endl;

    cout << "\n=== Pop Back ===" << endl;
    v.pop_back();
    cout << "Size after pop: " << v.get_size() << endl;
    cout << "Back after pop: " << v.get_back() << endl;

    cout << "\n=== Reserve ===" << endl;
    v.reserve(10);
    cout << "Capacity after reserve(10): " << v.capacity() << endl;

    cout << "\n=== Resize ===" << endl;
    v.resize(5);
    cout << "Size after resize(5): " << v.get_size() << endl;
    for (int i = 0; i < v.get_size(); i++) {
        cout << "v[" << i << "] = " << v[i] << endl;
    }

    cout << "\n=== Shrink to Fit ===" << endl;
    v.shrink_to_fit();
    cout << "Capacity after shrink_to_fit: " << v.capacity() << endl;

    cout << "\n=== Empty & Clear ===" << endl;
    cout << "Is empty? " << (v.empty() ? "Yes" : "No") << endl;
    v.clear();
    cout << "After clear - Size: " << v.get_size() << ", Is empty? " << (v.empty() ? "Yes" : "No") << endl;

    return 0;
}
