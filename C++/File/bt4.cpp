#include <iostream>
#include <fstream>
#include <string>
#include <vector>
using namespace std;
struct SinhVien
{
    string maSv;
    string hoTen;
    int tuoi;
    int diem;
};

void nhapDanhSach(vector<SinhVien> &ds, int n)
{
    for (int i = 0; i < n; i++)
    {
        SinhVien sv;
        cout << "Nhap thong tin sinh vien thu " << i + 1 << endl;
        cout << "Nhap ma sinh vien: ";
        cin >> sv.maSv;
        cout << "Nhap ho ten: ";
        cin.ignore();
        getline(cin, sv.hoTen);
        cout << "Nhap tuoi: ";
        cin >> sv.tuoi;
        cout << "Nhap diem: ";
        cin >> sv.diem;
        ds.push_back(sv);
    }
}

void ghiFile(const vector<SinhVien> &ds, const string &fileName)
{
    ofstream f(fileName);
    if (!f)
    {
        cout << "Khong mo duoc file";
        return;
    }
    for (const SinhVien &sv : ds)
    {
        // f << sv.maSv << " " << sv.hoTen << " " << sv.tuoi << " " << sv.diem << endl;
        f << sv.maSv << "," << sv.hoTen << "," << sv.tuoi << "," << sv.diem << "\n";
    }
    f.close();
}

void docFile(vector<SinhVien> &ds, const string &fileName)
{
    ifstream f(fileName);
    if (!f)
    {
        cout << "Khong mo duoc file";
        return;
    }
    ds.clear();
    SinhVien sv;
    string line;
    // while (f >> sv.maSv >> sv.hoTen >> sv.tuoi >> sv.diem)
    // {
    //     ds.push_back(sv);
    // }
    while (getline(f, line))
    {
        size_t pos1 = line.find(",");
        size_t pos2 = line.find(",", pos1 + 1);
        size_t pos3 = line.find(",", pos2 + 1);

        sv.maSv = line.substr(0, pos1);
        sv.hoTen = line.substr(pos1 + 1, pos2 - pos1 - 1);
        sv.tuoi = stoi(line.substr(pos2 + 1, pos3 - pos2 - 1));
        sv.diem = stoi(line.substr(pos3 + 1));
        ds.push_back(sv);
    }
    f.close();
}

void inDanhSach(const vector<SinhVien> &ds)
{
    for (const SinhVien &sv : ds)
    {
        cout << sv.maSv << " " << sv.hoTen << " " << sv.tuoi << " " << sv.diem << endl;
    }
}
int main()
{
    vector<SinhVien> ds, ds2;
    int n;
    cout << "Nhap so luong sinh vien: ";
    cin >> n;
    nhapDanhSach(ds, n);
    ghiFile(ds, "test.txt");
    docFile(ds2, "test.txt");
    inDanhSach(ds2);
    return 0;
}