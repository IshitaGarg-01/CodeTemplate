#include<bits/stdc++.h>
using namespace std;

/*

*/
int LongestSubstrWithoutReapeat(string s){
    int n=s.length();
    map<char,int>mp;
    int i=0,j=0;
    int ans=0;
    while(j<n){
        if(mp[s[j]]>0){
            mp[s[i]]--;
            i++;
        }
        else{
            mp[s[j]]++;
            j++;
        }
        ans=max(ans,j-i);
    }
    return ans;
}
int main(){
    string s="bbbb";
    cout<<LongestSubstrWithoutReapeat(s);
}