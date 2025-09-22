// Ghi và đọc chuỗi từ file.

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
    string s;
    while (getline(f, s))
    {
        cout << s << endl;
    }
    f.close();

    cout << "Nhap chuoi: ";
    getline(cin, s);
    ofstream f2("test.txt", ios::app);
    f2 << s;
    f2.close();

    ifstream f3("test.txt");
    if (!f3)
    {
        cout << "Khong mo duoc file";
        return 0;
    }

    while (getline(f3, s))
    {
        cout << s << endl;
    }
    f3.close();
    return 0;
}