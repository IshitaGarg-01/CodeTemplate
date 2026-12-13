class MinStack {
public:
// top pop and top are by default o(1)- we can use the inbuilt functipns
// For min we need to maintain min on top so that we do it in o(1)
    stack<int>st;
    stack<int>minst;
    MinStack() {
        
    }
    
    void push(int value) {
        st.push(value);

        if(!minst.empty())
        {
            // keep pushing minimum
            int mini=min(minst.top(),value);
            minst.push(mini);
        }
        else
        {
            minst.push(value);
        }

    }
    
    void pop() {
        
        if(!st.empty())
        {
            st.pop();
            minst.pop();
            
        }
    }
    
    int top() {

        return st.top();
        
    }
    
    int getMin() {
        return minst.top();
    }
};

/**
 * Your MinStack object will be instantiated and called as such:
 * MinStack* obj = new MinStack();
 * obj->push(value);
 * obj->pop();
 * int param_3 = obj->top();
 * int param_4 = obj->getMin();
 */

class MaxStack {
public:
    stack<int> st;
    stack<int> maxst;

    MaxStack() {
    }

    void push(int value) {
        st.push(value);
        if (maxst.empty()) {
            maxst.push(value);
        } else {
            maxst.push(max(maxst.top(), value));
        }
    }

    void pop() {
        if (!st.empty()) {
            st.pop();
            maxst.pop();
        }
    }

    int top() {
        return st.top();
    }

    int getMax() {
        return maxst.top();
    }
};