// Class Car: thuộc tính (hãng, năm, giá), viết constructor/destructor.

#include <iostream>
#include <string>
using namespace std;

class Car
{
private:
    string brand;
    int year;
    double price;

public:
    Car() : brand("unknown"), year(0), price(0.0)
    {
        cout << "Car created" << endl;
    };
    Car(string brand, int year, double price) : brand(brand), year(year), price(price)
    {
        cout << "Car " << brand << " created" << endl;
    };
    ~Car()
    {
        cout << "Car " << brand << " destroyed" << endl;
    };
    void display() const
    {
        cout << "Brand: " << brand << endl;
        cout << "Year: " << year << endl;
        cout << "Price: " << price << endl;
    };
};
int main()
{
    Car car1;
    Car car2("Toyota", 2022, 1000000.0);
    car1.display();
    car2.display();
    return 0;
}