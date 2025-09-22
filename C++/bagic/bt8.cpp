// kiểm tra số nguyên tố
#include <iostream>
#include <math.h>
using namespace std;
int main()
{
    int n;
    cout << "Nhap n: ";
    cin >> n;
    int dem = 0;
    for (int i = 2; i <= sqrt(n); i++)
    {
        if (n % i == 0)
        {
            cout << n << " khong la so nguyen to." << endl;
            dem++;
            break;
        }
    }
    if (dem == 0)
    {
        cout << n << " la so nguyen to." << endl;
    }
    return 0;
}