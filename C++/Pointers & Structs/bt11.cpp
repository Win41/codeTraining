// Viết hàm trả về con trỏ chứa mảng số nguyên ngẫu nhiên.
#include <iostream>
#include <cstdlib>
#include <ctime>
using namespace std;

int *createArray(int n, int min = 0, int max = 100)
{
    if (n <= 0)
        return nullptr;
    int *arr = new int[n];
    for (int i = 0; i < n; i++)
    {
        arr[i] = rand() % (max - min + 1) + min;
    }
    return arr;
}

void printArray(int *arr, int n)
{
    for (int i = 0; i < n; i++)
    {
        cout << arr[i] << " ";
    }
    cout << endl;
}
int main()
{
    srand(time(0));
    int n;
    cin >> n;
    int *arr = createArray(n, 1, 50);
    printArray(arr, n);
    delete[] arr;
    return 0;
}