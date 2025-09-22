// Tính tổng và trung bình cộng mảng.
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

    int sum = 0, average = 0;
    for (int i = 0; i < n; i++)
    {
        sum += a[i];
    }

    average = sum / n;
    cout << "Sum: " << sum << endl;
    cout << "Average: " << average << endl;

    return 0;
}