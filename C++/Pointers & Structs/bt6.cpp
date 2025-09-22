#include <iostream>
#include <string>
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
    cout << "Nhap ten: ";
    getline(cin, s.name);
    cout << "Nhap tuoi: ";
    cin >> s.age;
    cout << "Nhap diem: ";
    cin >> s.score;
    cin.ignore();
}

void output(student s)
{
    cout << "Ten: " << s.name << endl;
    cout << "Tuoi: " << s.age << endl;
    cout << "Diem: " << s.score << endl;
}
int main()
{
    student s;
    input(s);
    output(s);
    return 0;
}