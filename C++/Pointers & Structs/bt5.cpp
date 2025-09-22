// Viết hàm trả về giá trị lớn nhất trong mảng (dùng con trỏ).
#include <iostream>
using namespace std;
int findMax(int *arr, int n)
{
    int *p = arr;
    int max = *p;
    for (int i = 1; i < n; i++)
    {
        if (*(p + i) > max)
        {
            max = *(p + i);
        }
    }
    return max;
}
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
    cout << endl;
    cout << findMax(arr, n);
    delete[] arr;
    return 0;
}