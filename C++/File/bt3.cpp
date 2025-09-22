// Đọc dãy số từ file và tính tổng.

#include <iostream>
#include <fstream>
using namespace std;

int main()
{
    int n, sum = 0;
    ifstream f("test.txt");
    while (f >> n)
    {
        sum += n;
    }
    cout << "Tong la: " << sum;
    f.close();
    return 0;
}