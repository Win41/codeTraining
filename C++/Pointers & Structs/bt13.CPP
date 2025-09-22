//Tìm giá trị lớn nhất trong mảng bằng con trỏ.
#include <iostream>
using namespace std;
int findMax(int *arr, int n)
{
    int max = *arr;
    for (int i = 1; i < n; i++)
    {
        if (*(arr + i) > max)
        {
            max = *(arr + i);
        }
    }
    return max;
}
int main()
{
    int n;
    cin >> n;
    int *arr = new int[n];
    for (int i = 0; i < n; i++)
    {
        cin >> *(arr + i);
    }
    int max = findMax(arr, n);
    cout << max;
    delete[] arr;
    return 0;
}