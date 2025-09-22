// Cấp phát động mảng chuỗi → nhập & in ra.
#include <iostream>
#include <string>
using namespace std;

void inputArrayString(string *s, int n)
{
    cin.ignore();
    for (int i = 0; i < n; i++)
    {
        getline(cin, s[i]);
    }
}

void outputArrayString(string *s, int n)
{
    for (int i = 0; i < n; i++)
    {
        cout << s[i] << endl;
    }
}
int main()
{
    int n;
    cin >> n;
    string *s = new string[n];
    inputArrayString(s, n);
    outputArrayString(s, n);
    delete[] s;
    return 0;
}