// Viết hàm đệ quy kiểm tra số nguyên tố.
#include <iostream>
using namespace std;
bool isPrime(int n, int i)
{

    if (n <= 2)
        return false;
    if (n % i == 0)
        return false;
    if (i * i > n)
        return true;
    return isPrime(n, i + 1);
}

bool isPrime(int n)
{
    return isPrime(n, 2);
}
int main()
{
    int n;
    cin >> n;
    cout << isPrime(n) << endl;
    return 0;
}