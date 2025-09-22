// Đếm số ký tự, số chữ, số số trong mảng.
#include <iostream>
#include <string>
using namespace std;

int main()
{
    string str;
    getline(cin, str);

    int soKyTu = str.length();
    int soChuCai = 0, soChuSo = 0;

    for (char c : str)
    {
        if (isalpha(c))
        {
            soChuCai++;
        }
        else if (isdigit(c))
        {
            soChuSo++;
        }
    }

    cout << "So ky tu: " << soKyTu << endl;
    cout << "So chu cai: " << soChuCai << endl;
    cout << "So chu so: " << soChuSo << endl;

    return 0;
}