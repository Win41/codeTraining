// tính chu vi diện tích hình tròn khi biết bán kính hình tròn
#include <iostream>
using namespace std;
int main()
{
    double r;
    cout << "Nhap ban kinh: ";
    cin >> r;
    cout << "Chu vi: " << 2 * 3.14 * r << endl;
    cout << "Dien tich: " << 3.14 * r * r << endl;
    return 0;
}