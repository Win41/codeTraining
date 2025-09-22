// Class Animal: hàm ảo makeSound() → Dog, Cat, Cow.

#include <iostream>
#include <vector>
using namespace std;

class Animal
{
public:
    virtual void makeSound() const = 0;
    virtual ~Animal() {}
};
class Dog : public Animal
{
public:
    void makeSound() const override
    {
        cout << "Woof!" << endl;
    }
};
class Cat : public Animal
{
public:
    void makeSound() const override
    {
        cout << "Meow!" << endl;
    }
};
class Cow : public Animal
{
public:
    void makeSound() const override
    {
        cout << "Moo!" << endl;
    }
};
int main()
{
    vector<Animal *> animals;
    animals.push_back(new Dog());
    animals.push_back(new Cat());
    animals.push_back(new Cow());
    for (Animal *animal : animals)
    {
        animal->makeSound();
        delete animal;
    }
    return 0;
}