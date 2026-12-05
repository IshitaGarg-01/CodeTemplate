/*

Rabin Karp is a string searching algorithm that uses hashing to find a pattern in a text.
it is a rolling hash algorithm.

rolling hash has a base prime number and a modulo number.

hash[i] = (hash[i-1] * pow(base,i) + s[i]) % modulo
*/

#include<bits/stdc++.h>
using namespace std;

bool check(string text, string pattern, int pos){
    int n=text.length();
    int m=pattern.length();
    for(int i=0;i<m;i++){
        if(text[pos+i]!=pattern[i]){
            return false;
        }
    }
    return true;
}

int RabinKarp(string text, string pattern){
    int n=text.length();
    int m=pattern.length();

    int base=31;
    int modulo=1e9+7;

    int hash_pattern=0;
    for(int i=0;i<m;i++){
        hash_pattern=(hash_pattern * base + pattern[i]) % modulo;
    }

    int hash_text=0;
    for(int i=0;i<m;i++){
        hash_text=(hash_text * base + text[i]) % modulo;
    }

    for(int i=m;i<n;i++){
        hash_text=((hash_text - text[i-m] * pow(base,m)) * base + text[i]) % modulo;
        if(hash_text<0){
            hash_text+=modulo;
        }
        if(hash_text==hash_pattern){
            return check(text,pattern,i-m);
        }
    }
    return -1;

}
int main(){
    return 0;
}