// Viết hàm đệ quy in dãy số từ 1 → n.
#include <iostream>
using namespace std;
void print(int n)
{
    if (n == 0)
        return;
    print(n - 1);
    cout << n << " ";
}

int main()
{
    int n;
    cin >> n;
    print(n);
    return 0;
}