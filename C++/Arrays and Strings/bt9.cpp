// Xóa phần tử tại vị trí k.

// Thêm phần tử vào vị trí k.
#include <iostream>
using namespace std;

void deleteElement(int a[], int n, int x)
{
    for (int i = x; i < n - 1; i++)
    {
        a[i] = a[i + 1];
    }
    n--;
}

void insertElement(int a[], int n, int x, int y)
{
    for (int i = n; i > x; i--)
    {
        a[i] = a[i - 1];
    }
    a[x] = y;
}
int main()
{
    int n;
    cin >> n;
    int a[n];
    for (int i = 0; i < n; i++)
    {
        cin >> a[i];
    }

    int x, y;
    cin >> x >> y;
    deleteElement(a, n, x);
    insertElement(a, n, x, y);
    for (int i = 0; i < n; i++)
    {
        cout << a[i] << " ";
    }

    return 0;
}