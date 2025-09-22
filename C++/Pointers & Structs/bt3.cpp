// Cấp phát động mảng, nhập n số, tính tổng.
#include <iostream>
using namespace std;

int main()
{
    int n;
    cin >> n;

    // cấp phát mảng động
    int *arr = new int[n];
    for (int i = 0; i < n; i++)
    {
        cin >> arr[i];
    }
    for (int i = 0; i < n; i++)
    {
        cout << arr[i] << " ";
    }
    delete[] arr;
    return 0;
}