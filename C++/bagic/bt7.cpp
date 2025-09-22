//in dẫy fibonacci n số nguyên
#include <iostream>
using namespace std;
int main()
{
    int n;
    cout << "Nhap n: "; cin >> n;
    int a = 1, b = 1;
    cout << a << " " << b << " ";
    for (int i = 3; i <= n; i++) {
        int c = a + b;
        cout << c << " ";
        a = b;
        b = c;
    }
    return 0;
}