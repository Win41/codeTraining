// Class Account: sử dụng friend function để truy cập private data.
#include <iostream>
#include <string>
using namespace std;

class Account
{
private:
    int id;
    string name;
    double balance;

public:
    Account(int i, string n, double b) : id(i), name(n), balance(b) {}
    friend void deposit(Account &acc, double amount);
    friend void withdraw(Account &acc, double amount);
    friend void showInfo(Account &acc);
};

void deposit(Account &acc, double amount)
{
    acc.balance += amount;
    cout << "Da gui " << amount << " VND , so du hien tai: " << acc.balance << endl;
}

void withdraw(Account &acc, double amount)
{
    if (acc.balance >= amount)
    {
        acc.balance -= amount;
        cout << "Da rut " << amount << " VND , so du hien tai: " << acc.balance << endl;
    }
    else
        cout << "So tien rut khong du" << endl;
}

void showInfo(Account &acc)
{
    cout << "ID: " << acc.id << endl;
    cout << "Name: " << acc.name << endl;
    cout << "Balance: " << acc.balance << endl;
}
int main()
{
    Account acc(1, "Nguyen Van A", 5000.0);
    showInfo(acc);
    deposit(acc, 500.0);
    withdraw(acc, 200.0);
    withdraw(acc, 6000.0);
    return 0;
}