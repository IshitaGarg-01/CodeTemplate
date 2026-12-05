#include<bits/stdc++.h>
using namespace std;

int main(){

    string s= string(5,'n');
    string s2="piyush";
    string s3;
    getline(cin,s3);  // input s3 with space.

    s.append(s2);
    s+=s2;

    s3.clear();

    s2.compare(s);    // if positive s2>s;

    s2.erase(3);   // delete s2[3];
    s2.erase(3,3); // delete from s2[3] to length 3;

    int x= s2.find("iy");

    s2.insert(2,"lol");

    x=s2.length();

    string s4=s2.substr(3,2);  // start, length

    int y=stoi("45");
    string z=to_string(28428);

    sort(s2.begin(),s2.end(), greater<char>());
}