// Quản lý danh bạ (struct gồm tên, số điện thoại).
#include <iostream>
#include <string>
#include <vector>
#include <algorithm>
#include <limits>
using namespace std;
struct student
{
    string name;
    string phone;
};

void input(student &s)
{
    // cin.ignore(numeric_limits<streamsize>::max(), '\n');
    cout << "Nhap ten: ";
    getline(cin, s.name);
    cout << "Nhap so dien thoai: ";
    getline(cin, s.phone);
}

void output(student s)
{
    cout << "Ten: " << s.name << endl;
    cout << "So dien thoai: " << s.phone << endl;
}

int main()
{
    int n;
    cin >> n;
    cin.ignore();
    vector<student> s(n);
    for (int i = 0; i < n; i++)
    {
        cout << "Nhap sinh vien thu " << i + 1 << endl;
        input(s[i]);
    }
    for (auto &i : s)
    {
        output(i);
    }

    string name;
    cout << "Nhap ten sinh vien can tim: ";
    // cin.ignore(numeric_limits<streamsize>::max(), '\n');
    getline(cin, name);

    bool flag = false;
    for (auto &i : s)
    {
        if (i.name == name)
        {
            cout << "Tim thay sinh vien " << name << endl;
            output(i);
            flag = true;
            break;
        }
    }
    if (!flag)
    {
        cout << "Khong tim thay sinh vien " << name << endl;
    }

    sort(s.begin(), s.end(), [](student a, student b)
         { return a.name < b.name; });
    cout << "Danh sach sinh vien theo thu tu tang dan theo ten: " << endl;
    for (auto &i : s)
    {
        output(i);
    }
    return 0;
}