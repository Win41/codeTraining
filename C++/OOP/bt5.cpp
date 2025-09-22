// Class Vector2D: tính tổng, hiệu vector (operator overloading).

#include <iostream>
using namespace std;

class Vector2D
{
private:
    double x, y;
public:
    Vector2D(double x = 0, double y = 0) : x(x), y(y) {}
    Vector2D operator+(const Vector2D& v)
    {
        return Vector2D(x + v.x, y + v.y);
    }
    Vector2D operator-(const Vector2D& v)
    {
        return Vector2D(x - v.x, y - v.y);
    }
    void display()
    {
        cout << "(" << x << ", " << y << ")" << endl;
    }
};

int main() {
    Vector2D v1(3, 4);
    Vector2D v2(1, 2);

    Vector2D sum = v1 + v2;    // gọi operator+
    Vector2D diff = v1 - v2;   // gọi operator-

    cout << "v1 = "; v1.display();
    cout << "v2 = "; v2.display();
    cout << "v1 + v2 = "; sum.display();
    cout << "v1 - v2 = "; diff.display();

    return 0;
}