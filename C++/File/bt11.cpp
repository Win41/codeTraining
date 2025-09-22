// Sao chép nội dung từ file A sang file B.

#include <iostream>
#include <fstream>
using namespace std;

int main() {
    ifstream f1("A.txt");
    if(!f1) {
        cout << "Khong mo duoc file A.txt";
        return 0;
    }
    ofstream f2("B.txt");
    if(!f2) {
        cout << "Khong mo duoc file B.txt";
        return 0;
    }
    string line;
    while(getline(f1, line)) {
        f2 << line << endl;
    }
    f1.close();
    f2.close();
    return 0;
}