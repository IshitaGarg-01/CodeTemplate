#include<bits/stdc++.h>
using namespace std;

/*
suboptimal solution is using premax and suffix max
*/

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

int main(){

}