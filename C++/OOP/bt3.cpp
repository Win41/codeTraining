// Class BankAccount: gửi tiền, rút tiền, kiểm tra số dư.

#include <iostream>
using namespace std;

class BankAccount
{
private:
    string name;
    string account_number;
    double balance = 0;

public:
    BankAccount()
    {
        name = "";
        account_number = "";
        balance = 0;
    }
    BankAccount(string name, string account_number, double balance)
    {
        this->name = name;
        this->account_number = account_number;
        if (balance >= 0)
            this->balance = balance;
        else
        {
            this->balance = 0;
            cout << "⚠️ So du khoi tao khong hop le. Dat ve 0.\n";
        }
    }
    void deposit(double amount)
    {
        if (amount > 0)
        {
            balance += amount;
            cout << "✅ Da gui " << amount << " VND vao tai khoan.\n";
        }
        else
        {
            cout << "⚠️ So tien gui phai lon hon 0.\n";
        }
    }
    void withdraw(double amount)
    {
        if (amount <= 0)
        {
            cout << "⚠️ So tien rut phai lon hon 0.\n";
        }
        else if (amount > balance)
        {
            cout << "❌ So tien rut khong du.\n";
        }
        else
        {
            balance -= amount;
            cout << "💸 Da rut " << amount << " VND ra khoi tai khoan.\n";
        }
    }
    double get_balance()
    {
        return balance;
    }
    void checkBalance()
    {
        cout << "👤 Chu tai khoan: " << name << endl;
        cout << "🏦 So tai khoan: " << account_number << endl;
        cout << "💰 So du hien tai: " << balance << " VND\n";
    }
};

int main()
{
    BankAccount acc1("Nguyen Van A", "123456789", 100000);
    acc1.checkBalance();
    acc1.deposit(100000);
    acc1.checkBalance();
    acc1.withdraw(50000);
    acc1.checkBalance();
    return 0;
}