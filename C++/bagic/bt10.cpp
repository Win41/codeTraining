// đổi số từ hệ thập phân sang hệ nhị phân
#include <iostream>
using namespace std;
int main()
{
    int n, i = 0, kq = 0, t = 1;
    cout << "Nhap n: ";
    cin >> n;
    while (n > 0)
    {
        kq += (n % 2) * t;
        n /= 2;
        t *= 10;
        i++;
    }
    cout << "So nhi phan la: " << kq << endl;
    return 0;
}