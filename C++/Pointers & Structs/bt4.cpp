// Viết hàm đảo ngược mảng bằng con trỏ.
#include <iostream>
using namespace std;
void reverseArray(int *arr, int n)
{
    int *left = arr;
    int *right = arr + n - 1;
    while (left < right)
    {
        int temp = *left;
        *left = *right;
        *right = temp;
        left++;
        right--;
    }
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

    reverseArray(arr, n);

    for (int i = 0; i < n; i++)
    {
        cout << arr[i] << " ";
    }
    delete[] arr;
    return 0;
}