// Danh sách liên kết đơn: thêm, xoá, in danh sách.
#include <iostream>
using namespace std;

struct Node
{
    int data;
    Node *next;
};

Node *createNode(int x)
{
    Node *p = new Node;
    p->data = x;
    p->next = nullptr;
    return p;
}

void insertEnd(Node *&head, int x)
{
    Node *p = createNode(x);
    if (head == nullptr)
    {
        head = p;
    }
    else
    {
        Node *q = head;
        while (q->next != nullptr)
        {
            q = q->next;
        }
        q->next = p;
    }
}

void deleteNode(Node *&head, int x)
{
    if (head == nullptr)
        return;
    if (head->data == x)
    {
        Node *p = head;
        head = head->next;
        delete p;
    }
    else
    {
        Node *prev = head;
        Node *p = head->next;
        while (p != nullptr && p->data != x)
        {
            prev = p;
            p = p->next;
        }
        if (p != nullptr)
        {
            prev->next = p->next;
            delete p;
        }
    }
}

void printList(Node *head)
{
    Node *p = head;
    while (p != nullptr)
    {
        cout << p->data << " ";
        p = p->next;
    }
    cout << endl;
}

void freeList(Node *head)
{
    Node *p = head;
    while (p != nullptr)
    {
        Node *q = p;
        p = p->next;
        delete q;
    }
}

int main()
{
    Node *head = nullptr;
    int n, x;
    cin >> n;
    for (int i = 0; i < n; i++)
    {
        cin >> x;
        insertEnd(head, x);
    }
    printList(head);
    cin >> x;
    deleteNode(head, x);
    printList(head);
    freeList(head);
    return 0;
}