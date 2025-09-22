// Class Employee: class cha → class con Manager, Worker (kế thừa).
#include <iostream>
#include <string>
#include <vector>
#include <memory>
using namespace std;

class employee
{
protected:
    string name;
    int age;
    double salary;

public:
    employee(const string &name, int age, double salary) : name(name), age(age), salary(salary) {}
    virtual ~employee() {}

    virtual void displayInfo() const
    {
        cout << "Name: " << name << ", Age: " << age << ", Salary: " << salary << endl;
    }
    virtual double getSalary() const
    {
        return salary;
    }
};

class manager : public employee
{
private:
    double bonus;

public:
    manager(const string &name, int age, double salary, double bonus) : employee(name, age, salary), bonus(bonus) {}
    void displayInfo() const override
    {
        employee::displayInfo();
        cout << "Bonus: " << bonus << endl;
    }
    double getSalary() const override
    {
        return employee::getSalary() + bonus;
    }
};
class worker : public employee
{
private:
    double overtimeHours;
    double overtimeRate;

public:
    worker(const string &name, int age, double salary, double overtimeHours, double overtimeRate) : employee(name, age, salary), overtimeHours(overtimeHours), overtimeRate(overtimeRate) {}
    void displayInfo() const override
    {
        employee::displayInfo();
        cout << "Overtime Hours: " << overtimeHours << ", Overtime Rate: " << overtimeRate << endl;
    }
    double getSalary() const override
    {
        return employee::getSalary() + overtimeHours * overtimeRate;
    }
};

int main()
{
    vector<unique_ptr<employee>> staff;

    staff.push_back(make_unique<manager>("John Doe", 30, 50000.0, 10000.0));
    staff.push_back(make_unique<worker>("Jane Smith", 25, 40000.0, 10.0, 20.0));

    for (const auto &emp : staff)
    {
        emp->displayInfo();
    }

    return 0;
}
// ... (các khai báo lớp như trên)
// int main()
// {
//     vector<unique_ptr<employee>> staff;
//     int choice = 0;
//     while (true)
//     {
//         cout << "1: Add Manager  2: Add Worker  3: List  0: Exit\n> ";
//         if (!(cin >> choice))
//             break;
//         if (choice == 0)
//             break;
//         if (choice == 1)
//         {
//             string name;
//             int age;
//             double base, bonus;
//             cout << "Name: ";
//             cin >> ws;
//             getline(cin, name);
//             cout << "Age: ";
//             cin >> age;
//             cout << "Base salary: ";
//             cin >> base;
//             cout << "Bonus: ";
//             cin >> bonus;
//             staff.push_back(make_unique<manager>(name, age, base, bonus));
//         }
//         else if (choice == 2)
//         {
//             string name;
//             int age;
//             double base;
//             int hours;
//             double rate;
//             cout << "Name: ";
//             cin >> ws;
//             getline(cin, name);
//             cout << "Age: ";
//             cin >> age;
//             cout << "Base salary: ";
//             cin >> base;
//             cout << "Overtime hours: ";
//             cin >> hours;
//             cout << "Overtime rate: ";
//             cin >> rate;
//             staff.push_back(make_unique<worker>(name, age, base, hours, rate));
//         }
//         else if (choice == 3)
//         {
//             for (const auto &e : staff)
//                 e->displayInfo();
//         }
//     }
//     return 0;
// }
