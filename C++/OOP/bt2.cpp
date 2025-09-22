// Class Student: thuộc tính (tên, điểm), hàm in thông tin.

#include <iostream>
using namespace std;

class student
{
private:
    string name;
    double mark;

public:
    student()
    {
        name = "";
        mark = 0.0;
    }
    student(string name, double mark)
    {
        this->name = name;
        this->mark = mark;
    }
    void input()
    {
        getline(cin, name);
        cin >> mark;
        cin.ignore();
    }
    void display()
    {
        cout << "Name: " << name << endl;
        cout << "Mark: " << mark << endl;
    }
};

int main()
{
    student s;
    s.input();
    s.display();

    student S2("Nguyen Van A", 8.5);
    S2.display();
    return 0;
}