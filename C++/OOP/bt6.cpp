// Class Fraction: rút gọn phân số, cộng/trừ/nhân/chia phân số.

#include <iostream>
#include <numeric>
#include <stdexcept>
using namespace std;
long long gcd(long long a, long long b)
{
    while (b != 0)
    {
        long long r = b;
        b = a % b;
        a = r;
    }
    return a >= 0 ? a : -a;
}
class Fraction
{
private:
    long long numerator;
    long long denominator;

    void normalize()
    {
        if (denominator == 0)
        {
            throw "Phan so khong hop le";
        }
        long long ucln = gcd(llabs(numerator), llabs(denominator));
        numerator /= ucln;
        denominator /= ucln;
        if (denominator < 0)
        {
            numerator *= -1;
            denominator *= -1;
        }
    }

public:
    Fraction(long long numerator = 0, long long denominator = 1) : numerator(numerator), denominator(denominator)
    {
        normalize();
    }

    long long getNumerator() const
    {
        return numerator;
    }
    long long getDenominator() const
    {
        return denominator;
    }

    Fraction operator+(const Fraction &other) const
    {
        long long newDenominator = denominator * other.denominator;
        long long newNumerator = numerator * other.denominator + other.numerator * denominator;
        return Fraction(newNumerator, newDenominator);
    }

    Fraction operator-(const Fraction &other) const
    {
        long long newDenominator = denominator * other.denominator;
        long long newNumerator = numerator * other.denominator - other.numerator * denominator;
        return Fraction(newNumerator, newDenominator);
    }

    Fraction operator*(const Fraction &other) const
    {
        long long newDenominator = denominator * other.denominator;
        long long newNumerator = numerator * other.numerator;
        return Fraction(newNumerator, newDenominator);
    }

    Fraction operator/(const Fraction &other) const
    {
        if (other.numerator == 0)
        {
            throw "Phan so khong hop le";
        }
        long long newDenominator = denominator * other.numerator;
        long long newNumerator = numerator * other.denominator;
        return Fraction(newNumerator, newDenominator);
    }
    bool operator==(const Fraction &other) const
    {
        return numerator == other.numerator && denominator == other.denominator;
    }
    friend ostream &operator<<(ostream &os, const Fraction &fraction)
    {
        if (fraction.denominator == 1)
        {
            os << fraction.numerator;
            return os;
        }
        os << fraction.numerator << "/" << fraction.denominator;
        return os;
    }
    friend istream &operator>>(istream &is, Fraction &fraction)
    {
        long long numerator, denominator = 1;
        char c;
        if (!(is >> numerator))
        {
            is.setstate(ios::failbit);
        }
        if (is.peek() == '/')
        {
            is >> c;
            if (!(is >> denominator))
            {
                is.setstate(ios::failbit);
                return is;
            }
        }
        fraction.numerator = numerator;
        fraction.denominator = denominator;
        try
        {
            fraction.normalize();
        }
        catch (...)
        {
            is.setstate(ios::failbit);
        }
        return is;
    }
};
int main()
{
    try
    {
        Fraction a(3, 4);  // 3/4
        Fraction b(5, -6); // sẽ chuẩn hoá thành -5/6

        cout << "a = " << a << '\n';
        cout << "b = " << b << '\n';

        cout << "a + b = " << (a + b) << '\n';
        cout << "a - b = " << (a - b) << '\n';
        cout << "a * b = " << (a * b) << '\n';
        cout << "a / b = " << (a / b) << '\n';

        // Thử nhập
        cout << "Nhap phan so (dang a/b hoac a): ";
        Fraction x;
        if (cin >> x)
        {
            cout << "Ban vua nhap: " << x << '\n';
        }
        else
        {
            cout << "Nhap khong hop le.\n";
        }
    }
    catch (const exception &e)
    {
        cerr << "Loi: " << e.what() << '\n';
    }

    return 0;
}