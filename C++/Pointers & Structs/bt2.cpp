// Đổi giá trị 2 số nguyên bằng con trỏ.
#include <iostream>
using namespace std;

void swapPointer(int *a, int *b)
{
    int temp = *a;
    *a = *b;
    *b = temp;
}
int main()
{
    int a = 1, b = 2;
    cout << a << b << endl;
    swapPointer(&a, &b);
    cout << a << b << endl;
    return 0;
}