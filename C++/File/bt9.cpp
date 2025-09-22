// Đếm số dòng trong file.

#include <iostream>
#include <fstream>
#include <string>
using namespace std;

int main()
{
    ifstream f("test.txt");
    if (!f)
    {
        cout << "Khong mo duoc file";
        return 0;
    }
    int count = 0;
    string line;
    while (getline(f, line))
    {
        count++;
    }
    cout << "So dong trong file la: " << count;
    f.close();
    return 0;
}