// Kiểm tra chuỗi đối xứng (palindrome).

#include <iostream>
using namespace std;

int main()
{
    string s;
    getline(cin, s);
    for (int i = 0; i < ((int)s.size() / 2); i++)
    {
        if (s[i] != s[s.size() - i - 1])
        {
            cout << "NO";
            return 0;
        }
    }
    cout << "YES";
}