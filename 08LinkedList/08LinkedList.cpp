#include<bits/stdc++.h>
using namespace std;

class node{
    public:
    int data;
    node* next;

    node(int val){
        data=val;
        next=NULL;
    }
};

class linkedList{
    private:
    public:
    node* head;
    linkedList(){
        head=NULL;
    }
    void append(int val){
        node* n=new node(val);

        if(head==NULL){
            head=n;
            return;
        }

        node* temp=head;
        while(temp->next!=NULL){
            temp=temp->next;
        }

        temp->next=n;
        n->next=NULL;
    }

    void insertathead(int val){
        node* n=new node(val);
        n->next=head;
        head=n;
    }

    void insert(int val,int idx){
        node* n=new node(val);
        if(head==NULL){
            head=n;
            return;
        }
        if(idx==0){
            insertathead(val);
            return;
        }
        node* temp=head;
        while(idx>1 && temp!=NULL){
            temp=temp->next;
            idx--;
        }
        if(temp==NULL){
            return;
        }
        n->next=temp->next;
        temp->next=n;
    }

    void deletion(int idx){
        if(idx==0){
            node* tobedeleted=head;
            head=head->next;
            delete(tobedeleted);
            return;
        }
        node* temp=head;
        while(idx>1 && temp!=NULL){
            temp=temp->next;
            idx--;
        }
        if(temp==NULL){
            return;
        }
        node* tobedeleted=temp->next;
        if(tobedeleted==NULL){
            return;
        }
        temp->next=temp->next->next;
        delete(tobedeleted);
    }

    void reverse(){
        if(head==NULL){
            return;
        }
        node* prev=NULL;
        node* curr=head;
        node* nextptr;

        while(curr!=NULL){
            nextptr=curr->next;
            curr->next=prev;
            prev=curr;
            curr=nextptr;
        }

        head=prev;
    }

    node* recursiveReversehelper(node* &start){
        if(start==NULL || start->next==NULL){
            return start;
        }

        node* newhead=recursiveReversehelper(start->next);

        start->next->next=start;
        start->next=NULL;

        return newhead;
    }
    void recursiveReverse(){
        head=recursiveReversehelper(head);
    }

    node* reverseKnodeshelper(node* &start,int k){
        // reverse k nodes
        if(start==NULL){
            return NULL;
        }
        node* prev=NULL;
        node* curr=start;
        node* nextptr;

        int it=k;
        while(it>0 && curr!=NULL){
            nextptr=curr->next;
            curr->next=prev;
            prev=curr;
            curr=nextptr;
            it--;
        }

        // recursively add rest
        node* newhead=reverseKnodeshelper(curr,k);

        start->next=newhead;
        return prev;
    }
    void reverseKnodes(int k){
        head=reverseKnodeshelper(head,k);
    }

    void makecycle(int idx){
        if(head==NULL){
            return;
        }
        node* idxptr=head;
        while(idx>1 && idxptr!=NULL){
            idxptr=idxptr->next;
            idx--;
        }

        node* temp=head;
        while(temp->next!=NULL){
            temp=temp->next;
        }

        temp->next=idxptr; 
    }
    node* detectcycle(){
        if(head==NULL){
            return NULL;
        }
        node* slow=head;
        node* fast=head;

        bool flag=0;
        while(fast!=NULL && fast->next!=NULL){
            slow=slow->next;
            fast=fast->next->next;

            // cout<<slow->data<<" "<<fast->data<<"\n";
            if(slow==fast){
                flag=1;
                break;
            }
        }

        if(flag==1){
            slow=head;

            while(slow!=fast){
                slow=slow->next;
                fast=fast->next;
            }

            return slow;
        }
        else{
            return NULL;
        }
    }

    int length(){
        node* temp=head;
        int ct=0;
        while(temp!=NULL){
            temp=temp->next;
            ct++;
        }
        return ct;
    }

    node* merge(node* left,node* right){
        if(left==NULL){
            return right;
        }
        if(right==NULL){
            return left;
        }

        if(left->data<=right->data){
            left->next=merge(left->next,right);
            return left;
        }
        else{
            right->next=merge(left,right->next);
            return right;
        }
    }
    node* mergeSort(node* start){
        if(start==NULL || start->next==NULL){
            return start;
        }
        node* slow=start;
        node* fast=start->next;

        while(fast!=NULL && fast->next!=NULL){
            slow=slow->next;
            fast=fast->next->next;
        }

        node* left=start;
        node* right=slow->next;
        slow->next=NULL;

        node* newleft = mergeSort(left);
        node* newright = mergeSort(right);
        return merge(newleft,newright);
    }
    void sort(){
        head=mergeSort(head);
    }
    void print(){
        node* temp=head;
        while(temp!=NULL){
            cout<<temp->data<<" ";
            temp=temp->next;
        }
        cout<<endl;
    }


};


////// find intersection point of LL 
/*
find length of LL and get difference of them 
and increase the longer LL pointer to the difference
simultaneously increase the ptrs to get the intersection
*/

///// merge sortedLinkedList
node* merge(linkedList n1,linkedList n2){
    node* dummynode=new node(-1);
    node* ptr1=n1.head;
    node* ptr2=n2.head;
    node* ptr3=dummynode;


    while(ptr1!=NULL && ptr2!=NULL){
        if(ptr1->data<=ptr2->data){
            ptr3->next=ptr1;
            ptr1=ptr1->next;
        }
        else{
            ptr3->next=ptr2;
            ptr2=ptr2->next;
        }
        ptr3=ptr3->next;
    }
    while(ptr1!=NULL){
        ptr3->next=ptr1;
        ptr1=ptr1->next;
        ptr3=ptr3->next;
    }
    while(ptr2!=NULL){
        ptr3->next=ptr2;
        ptr2=ptr2->next;
        ptr3=ptr3->next;
    }
    return dummynode->next;
}

int main(){
    linkedList n;

    n.append(1);
    n.append(2);
    n.append(4);
    n.print();
    n.insertathead(0);
    n.print();
    n.insert(3,3);
    n.print();
    n.deletion(1);
    n.print();
    n.reverse();
    n.recursiveReverse();
    n.print();

    n.reverseKnodes(4);
    n.print();
    n.sort();
    n.print();

    linkedList nn;
    nn.append(0);   
    nn.append(1);   
    nn.append(2);   
    nn.append(3);   
    nn.append(4);   
    nn.append(5);   
    nn.append(6);   
    nn.append(7);   

    nn.print();
    nn.makecycle(4);

    node* cross=nn.detectcycle();

    cout<<(cross==NULL?-1:cross->data)<<endl;

    linkedList n1,n2;
    n1.append(0);
    n1.append(1);
    n1.append(2);
    n1.append(4);
    n1.append(6);
    n1.append(8);
    n2.append(3);
    n2.append(5);

    node* x=merge(n2,n1);
    
}