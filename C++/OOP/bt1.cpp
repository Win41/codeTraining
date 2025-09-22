// Class Rectangle: nhập chiều dài, rộng → tính chu vi, diện tích.

#include <iostream>
using namespace std;

class rectangle
{
private:
    double width;
    double length;

public:
    rectangle()
    {
        width = 0;
        length = 0;
    }
    rectangle(double width, double length)
    {
        set_length(length);
        set_width(width);
    }
    void set_width(double width)
    {
        if (width > 0)
        {
            this->width = width;
        }
        else
        {
            this->width = 1;
        }
    }
    void set_length(double length)
    {
        if (length > 0)
        {
            this->length = length;
        }
        else
        {
            this->length = 1;
        }
    }
    double get_width()
    {
        return width;
    }
    double get_length()
    {
        return length;
    }
    void input()
    {
        cin >> width >> length;
    }
    double perimeter()
    {
        return (width + length) * 2;
    }
    double area()
    {
        return width * length;
    }
    void display()
    {
        cout << "Width: " << width << endl;
        cout << "Length: " << length << endl;
        cout << "Perimeter: " << perimeter() << endl;
        cout << "Area: " << area() << endl;
    }
};

int main()
{
    rectangle r;
    r.set_width(5);
    r.set_length(6);
    r.input();
    r.display();
    return 0;
}