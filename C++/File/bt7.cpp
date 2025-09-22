// Đếm số từ trong một file văn bản.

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
    string word;
    while (f >> word)
    {
        count++;
    }
    cout << "So tu trong file la: " << count;
    cout << word << endl;
    f.close();
    return 0;
}