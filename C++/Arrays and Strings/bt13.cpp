// Đếm số lần xuất hiện của một phần tử trong mảng.
#include <iostream>
using namespace std;
int main()
{
    int n;
    cin >> n;
    int a[n];
    for (int i = 0; i < n; i++)
    {
        cin >> a[i];
    }

    int target, count = 0;
    cin >> target;
    for (int i = 0; i < n; i++)
    {
        if (a[i] == target)
        {
            count++;
        }
    }
    cout << count;
    return 0;
}