// Đọc file chứa số nguyên → tìm max, min.

#include <iostream>
#include <fstream>
#include <string>
using namespace std;
int main()
{

    ifstream f("test.txt");
    int n, max = INT_MIN, min = INT_MAX;
    while (f >> n)
    {
        if (max < n)
            max = n;
        if (min > n)
            min = n;
    }
    cout << "Max la: " << max << endl;
    cout << "Min la: " << min << endl;
    f.close();
    return 0;
}