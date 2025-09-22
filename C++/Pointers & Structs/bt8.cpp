// Tìm sinh viên có điểm cao nhất.
#include <iostream>
#include <string>
#include <algorithm>
#include <limits>
using namespace std;

struct student
{
    /* data */
    string name;
    int age;
    float score;
};

void input(student &s)
{
    cin.ignore(numeric_limits<streamsize>::max(), '\n');
    cout << "Nhap ten: ";
    getline(cin, s.name);
    cout << "Nhap tuoi: ";
    cin >> s.age;
    cout << "Nhap diem: ";
    cin >> s.score;
}

void output(student s)
{
    cout << "Ten: " << s.name << endl;
    cout << "Tuoi: " << s.age << endl;
    cout << "Diem: " << s.score << endl;
}
int main()
{
    int n;
    cin >> n;
    student *s = new student[n];

    for (int i = 0; i < n; i++)
    {
        cout << "Nhap sinh vien thu " << i + 1 << endl;
        input(s[i]);
    }

    auto it = max_element(s, s + n, [](const student a, const student b)
                          { return a.score < b.score; });

    cout << "Sinh vien co diem cao nhat la: " << endl;
    output(*it);

    delete[] s;
    return 0;
}