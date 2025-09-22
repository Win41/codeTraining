//tính giai thừa nguyên
#include <iostream>
using namespace std;
int main()
{
    int n;
    cout << "Nhap n: "; cin >> n;
    int gt = 1;
    for (int i = 1; i <= n; i++) gt *= i;
    cout << "Giai thua cua " << n << " la: " << gt << endl;
    return 0;
}