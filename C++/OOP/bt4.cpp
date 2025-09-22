// Class Complex: cộng, trừ 2 số phức (nạp chồng toán tử +, -).

#include <iostream>
using namespace std;

class Complex
{
private:
    double real, imaginary;

public:
    Complex(double real = 0, double imaginary = 0)
    {
        this->real = real;
        this->imaginary = imaginary;
    }

    Complex operator+(const Complex c)
    {
        return Complex(real + c.real, imaginary + c.imaginary);
    }
    Complex operator-(const Complex c)
    {
        return Complex(real - c.real, imaginary - c.imaginary);
    }
    void display()
    {
        cout << real << " + " << imaginary << "i" << endl;
    }
};

int main()
{
    Complex c1(1, 2), c2(3, 4), c3;
    c3 = c1 + c2;
    c3.display();
    c3 = c1 - c2;
    c3.display();
    return 0;
}