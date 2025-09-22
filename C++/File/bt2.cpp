// Ghi n số nguyên vào file text.

#include <iostream>
#include <fstream>
#include <string>
using namespace std;
int main()
{
    int n;
    cout << "Nhap so nguyen: ";
    cin >> n;
    ofstream f("test.txt");
    f << n;
    f.close();
    return 0;
}