#include <bits/stdc++.h>
const int M=1e9+7;
#define ll long long
using namespace std;

/*
identification is
if it is a array question then try to use stack or heap (if it is a sorting type)
*/

/*
nearest greater to right (first term greater than the element in the right)
1 3 2 4
3 4 4 -1

start from right to left
fill the stack like it has the greater element on the top but it should be increasing in fashion
like the stack would be
-1  ->  4 -1  ->  2 4 -1  ->  3 4 -1  ->  1 3 4 -1
*/
vector<int> NGR(vector<int>a){
    vector<int>ans;
    stack<int>st;
    int n=a.size();
    for(int i=n-1;i>=0;i--){
        if(st.size()==0){
            ans.push_back(-1);
        }
        else if(st.top()>a[i]){
            ans.push_back(st.top());
        }
        else{
            while(st.size()>0&&st.top()<=a[i]){
                st.pop();
            }
            if(st.size()==0){
                ans.push_back(-1);
            }
            else{
                ans.push_back(st.top());
            }
        }
        st.push(a[i]);
    }
    reverse(ans.begin(),ans.end());
    return ans;
}
vector<int> NGL(vector<int>a){
    vector<int>ans;
    stack<int>st;
    int n=a.size();
    for(int i=0;i<n;i++){
        if(st.size()==0){
            ans.push_back(-1);
        }
        else if(st.top()>a[i]){
            ans.push_back(st.top());
        }
        else{
            while(st.size()>0&&st.top()<=a[i]){
                st.pop();
            }
            if(st.size()==0){
                ans.push_back(-1);
            }
            else{
                ans.push_back(st.top());
            }
        }
        st.push(a[i]);
    }
    return ans;
}
vector<int> NSR(vector<int>a){
    vector<int>ans;
    stack<int>st;
    int n=a.size();
    for(int i=n-1;i>=0;i--){
        if(st.size()==0){
            ans.push_back(-1);
        }
        else if(st.top()<a[i]){
            ans.push_back(st.top());
        }
        else{
            while(st.size()>0&&st.top()>=a[i]){
                st.pop();
            }
            if(st.size()==0){
                ans.push_back(-1);
            }
            else{
                ans.push_back(st.top());
            }
        }
        st.push(a[i]);
    }
    reverse(ans.begin(),ans.end());
    return ans;
}
vector<int> NSL(vector<int>a){
    vector<int>ans;
    stack<int>st;
    int n=a.size();
    for(int i=0;i<n;i++){
        if(st.size()==0){
            ans.push_back(-1);
        }
        else if(st.top()<a[i]){
            ans.push_back(st.top());
        }
        else{
            while(st.size()>0&&st.top()<=a[i]){
                st.pop();
            }
            if(st.size()==0){
                ans.push_back(-1);
            }
            else{
                ans.push_back(st.top());
            }
        }
        st.push(a[i]);
    }
    return ans;
}

/*
give the count of elements smaller then the element on the left
find the NGL and output the elements between them
*/
vector<int> stockSpan(vector<int>a){
    vector<int>ans;
    stack<pair<int,int>>st;
    int n=a.size();
    for(int i=0;i<n;i++){
        if(st.size()==0){
            ans.push_back(i-(-1));
        }
        else if(st.top().first>a[i]){
            ans.push_back(i-st.top().second);
        }
        else{
            while(st.size()>0&&st.top().first<=a[i]){
                st.pop();
            }
            if(st.size()==0){
                ans.push_back(i-(-1));
            }
            else{
                ans.push_back(i-st.top().second);
            }
        }
        st.push({a[i],i});
    }
    return ans;
}

/*
find largest rectangle fitting in a histogram
get the NSL and NSR and find diff between them (length) and multiply it with element (height)
*/
vector<int>MAH_NSL(vector<int>&v){
    int n=v.size();
    vector<int>ans;
    stack<pair<int,int>>st;
    for(int i=0;i<n;i++){
        if(st.empty()){
            ans.push_back(-1);
        }
        else{
            if(st.top().first<v[i]){
                ans.push_back(st.top().second);
            }
            else{
                while(!st.empty()&&st.top().first>=v[i]){
                    st.pop();
                }
                if(st.empty()){
                    ans.push_back(-1);
                }
                else{
                    ans.push_back(st.top().second);
                }
            }
        }
        st.push({v[i],i});
    }
    return ans;
}
vector<int>MAH_NSR(vector<int>&v){
    int n=v.size();
    vector<int>ans;
    stack<pair<int,int>>st;
    for(int i=n-1;i>=0;i--){
        if(st.empty()){
            ans.push_back(n);
        }
        else{
            if(st.top().first<v[i]){
                ans.push_back(st.top().second);
            }
            else{
                while(!st.empty()&&st.top().first>=v[i]){
                    st.pop();
                }
                if(st.empty()){
                    ans.push_back(n);
                }
                else{
                    ans.push_back(st.top().second);
                }
            }
        }
        st.push({v[i],i});
    }
    reverse(ans.begin(),ans.end());
    return ans;
}
int MAH(vector < int > & v) {
    int n=v.size();
    // Write your code here
    vector<int>left=MAH_NSL(v);
    vector<int>right=MAH_NSR(v);
    int ans=INT_MIN;
    for(int i=0;i<n;i++){
        int width=right[i]-left[i]-1;
        ans=max(ans,v[i]*width);
    }
    return ans;
}

/*
maximum area in a binary matrix
by traversing in rows get an array of heights like a histogram
increase the height of element of array if we get 1 on that index in that particular row
or make it 0 if it is 0;
*/
int maxAreaRectangle(vector<vector<int>>a){
    int n=a.size();
    int m=a[0].size();
    vector<int>v(m,0);
    int mx=0;
    for(int i=0;i<n;i++){
        for(int j=0;j<m;j++){
            if(a[i][j]==0){
                v[j]=0;
            }
            else{
                v[j]+=a[i][j];
            }
        }
        mx=max(MAH(v),mx);
    }
    return mx;
}

/*
trap the water on a histogram
now in this case we have to get the greatest to right and left, doesn't matter to the position.
that must be done using premax arrays
atlast get min of them and take height over the current element subtract a[i];
*/
// better
int RainWaterDropping(vector<int>a){
    int n=a.size();
    vector<int>mxl(n);
    mxl[0]=a[0];
    vector<int>mxr(n);
    mxr[n-1]=a[n-1];
    for(int i=1;i<n;i++){
        mxl[i]=max(mxl[i-1],a[i]);
    }
    for(int i=n-2;i>=0;i--){
        mxr[i]=max(mxr[i+1],a[i]);
    }
    vector<int>height(n);
    int sum=0;
    for(int i=0;i<n;i++){
        height[i]=min(mxl[i],mxr[i])-a[i];
        sum+=height[i];
    }
    return sum;
}

/*
with two pointer technique and no space
we must eleminate the use of premax arrays like kodane does with presums
take a pointer to left and right
run till left<=right
make variables like maxleft and maxright to get the height limit
check is left one is higher or right
and checkif the it crosses the limit (maxleft/maxright)
or add that in the ans
*/
// best
int trap(vector < int > & height) {
    int n = height.size();
    int left = 0, right = n - 1;
    int res = 0;
    int maxLeft = 0, maxRight = 0;
    while (left <= right) {
        if (height[left] <= height[right]) {
            if (height[left] >= maxLeft) {
                maxLeft = height[left];
            }
            else {
                res += maxLeft - height[left];
            }
            left++;
        }
        else {
            if (height[right] >= maxRight) {
                maxRight = height[right];
            } else {
                res += maxRight - height[right];
            }
            right--;
        }
    }
    return res;
}

/*
push into stack check weather
the closing bracket gets a opening bracket without any operator in between
*/
// redundant paranthesis
bool RedPara(string s){
    int n=s.length();
    stack<char>st;
    for(int i=0;i<n;i++){
        if(s[i]!=')'){
            st.push(s[i]);
        }
        else if(s[i]>='a' && s[i]<='z'){

        }
        else{
            bool flag=0;
            while(!st.empty() && st.top()!='('){
                flag=1;
                st.pop();
            }
            st.pop();
            if(flag==0){
                return true;
            }
        }
    }
    return false;
}

/*
stack that can get min in one function
make an extra stack an store the element that are smaller than ss.top
means that the extra stack is in accending order
*/
class SpecialStack{
    stack<int>s;
    stack<int>ss;
    public:
        void push(int a){
            s.push(a);
            if(ss.size()==0||a<=ss.top()){
                ss.push(a);
            }
        }
        void pop(){
            if(s.size()==0){
                cout<<"empty\n";
                return;
            }
            int ans=s.top();
            s.pop();
            if(ans==ss.top()){
                ss.pop();
            }
        }
        int getmin(){
            if(ss.size()==0){
                return -1;
            }
            return ss.top();
        }
};

/*
eliminate the extra stack usage
get a minele as var
*/
class SpecialStack_2{
    stack<int>s;
    int minele;
    public:
        void push(int a){
            if(s.size()==0){
                s.push(a);
                minele=a;
            }
            else{
                if(a>=minele){
                    s.push(a);
                }
                else{
                    s.push(2*a-minele);
                    minele=a;
                }
            }
        }
        void pop(){
            if(s.size()==0){
                cout<<"empty\n";
                return;
            }
            if(s.top()>=minele){
                s.pop();
            }
            else{
                minele=2*minele-s.top();
                s.pop();
            }
        }
        int top(){
            if(s.size()==0){
                return -1;
            }
            if(s.top()>=minele){
                return s.top();
            }
            else{
                return minele;
            }
        }
        int getmin(){
            if(s.size()==0){
                return -1;
            }
            return minele;
        }
};


int main(){
    vector<int>A={5,1,1,0,6,8,8,7,7,2,0,4,3,0,5,5,9,5,3,2};

    return 0;
}