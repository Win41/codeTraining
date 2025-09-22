// Ghi một chuỗi vào file text.

#include <iostream>
#include <fstream>
#include <string>
using namespace std;

int main() {
    string s;
    cout << "Nhap chuoi: ";
    getline(cin, s);
    ofstream f("test.txt");
    f << s;
    f.close();
    return 0;
}