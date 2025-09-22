// Tính tổng các chử số của một số nguyên
#include <iostream>
using namespace std;
int main()
{
    int n;
    cout << "Nhap n: ";
    cin >> n;
    int sum = 0;
    while (n > 0)
    {
        sum += n % 10;
        n /= 10;
    }
    cout << "Tong cac chu so cua " << n << " la: " << sum << endl;
    return 0;
}