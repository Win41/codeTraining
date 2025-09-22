// Viết chương trình in giá trị và địa chỉ biến qua con trỏ.
#include <iostream>
using namespace std;
int main()
{
    int a = 1;
    int *p = &a;
    cout << a << endl;
    cout << &a << endl;
    cout << *p << endl;
    cout << p << endl;

    // địa chỉ cọn trỏ
    cout << &p << endl;

    // thay đổi gia trị
    *p = 2;
    cout << a << endl;
    return 0;
}