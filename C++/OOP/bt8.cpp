// Class Employee: class cha → class con Manager, Worker (kế thừa).
#include <iostream>
#include <vector>
#include <memory>
#include <cmath>
#include <iomanip>
#include <stdexcept>
using namespace std;

class shape
{
public:
    virtual ~shape() = default;
    virtual double area() const = 0;
    virtual double perimeter() const = 0;
    virtual void print() const = 0;
};

class circle : public shape
{
private:
    double radius;

public:
    circle(double radius) : radius(radius) {}
    double area() const override
    {
        return M_PI * radius * radius;
    }
    double perimeter() const override
    {
        return 2 * M_PI * radius;
    }
    void print() const override
    {
        cout << "Circle with radius " << radius << endl;
    }
};
class square : public shape
{
private:
    double side;

public:
    square(double side) : side(side) {}
    double area() const override
    {
        return side * side;
    }
    double perimeter() const override
    {
        return 4 * side;
    }
    void print() const override
    {
        cout << "Square with side " << side << endl;
    }
};
class triangle : public shape
{
private:
    double base;
    double height;

public:
    triangle(double base, double height) : base(base), height(height) {}
    double area() const override
    {
        return 0.5 * base * height;
    }
    double perimeter() const override
    {
        return base + height + sqrt(base * base + height * height);
    }
    void print() const override
    {
        cout << "Triangle with base " << base << " and height " << height << endl;
    }
};

// int main()
// {
//     vector<unique_ptr<shape>> shapes;
//     shapes.push_back(make_unique<circle>(5.0));
//     shapes.push_back(make_unique<square>(4.0));
//     shapes.push_back(make_unique<triangle>(3.0, 6.0));
//     for (const auto &shape : shapes)
//     {
//         shape->print();
//         cout << "Area: " << shape->area() << endl;
//         cout << "Perimeter: " << shape->perimeter() << endl;
//         cout << endl;
//     }

//     return 0;
// }

int main()
{
    shape *s1 = new circle(5.0);
    shape *s2 = new square(4.0);
    shape *s3 = new triangle(3.0, 6.0);
    shape *ar[] = {s1, s2, s3};
    for (int i = 0; i < 3; i++)
    {
        ar[i]->print();
        cout << "Area: " << ar[i]->area() << endl;
        cout << "Perimeter: " << ar[i]->perimeter() << endl;
        cout << endl;
    }
    delete s1;
    delete s2;
    delete s3;
    return 0;
}