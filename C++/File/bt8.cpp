// Viết chương trình ghép 2 file văn bản thành 1 file.

#include <iostream>
#include <fstream>
#include <string>
using namespace std;

int main()
{
    ifstream f1("A.txt");
    ifstream f2("B.txt");
    ofstream f3("C.txt");
    string line1, line2;
    while (getline(f1, line1))
    {
        f3 << line1 << endl;
    }
    while (getline(f2, line2))
    {
        f3 << line2 << endl;
    }
    f1.close();
    f2.close();
    f3.close();
    return 0;
}