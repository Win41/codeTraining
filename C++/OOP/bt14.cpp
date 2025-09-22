// Quản lý học sinh (class Student) → đọc/ghi danh sách từ file.
#include <iostream>
#include <vector>
#include <fstream>
#include <string>
using namespace std;

class Student
{
private:
    int id;
    string name;
    int age;
    double gpa;

public:
    Student() : id(0), age(0), gpa(0.0) {}
    Student(int id, string name, int age, double gpa) : id(id), name(name), age(age), gpa(gpa) {}
    int get_id() const { return id; }
    string get_name() const { return name; }
    int get_age() const { return age; }
    double get_gpa() const { return gpa; }
    void input()
    {
        cout << "ID: ";
        cin >> id;
        cout << "Name: ";
        cin.ignore();
        getline(cin, name);
        cout << "Age: ";
        cin >> age;
        cout << "GPA: ";
        cin >> gpa;
    }
    void display() const
    {
        cout << id << " - " << name << " - " << age << " tuoi - GPA: " << gpa << endl;
    }
    void write_to_file(ofstream &file) const
    {
        file << id << "," << name << "," << age << "," << gpa << "\n";
    }
    static Student read_from_file(const string &line)
    {
        Student st;
        size_t pos1 = line.find(',');
        size_t pos2 = line.find(',', pos1 + 1);
        size_t pos3 = line.find(',', pos2 + 1);

        st.id = stoi(line.substr(0, pos1));
        st.name = line.substr(pos1 + 1, pos2 - pos1 - 1);
        st.age = stoi(line.substr(pos2 + 1, pos3 - pos2 - 1));
        st.gpa = stod(line.substr(pos3 + 1));
        return st;
    }
};
class StudentManager
{
private:
    vector<Student> list;

public:
    void add_student()
    {
        Student st;
        st.input();
        list.push_back(st);
    }
    void display()
    {
        cout << "--- Danh sach hoc sinh ---\n";
        for (const auto &s : list)
        {
            s.display();
        }
    }
    void save_to_file(const string &filename)
    {
        ofstream file(filename);
        if (!file.is_open())
        {
            cout << "Khong mo duoc file" << endl;
            return;
        }
        for (const auto &s : list)
        {
            s.write_to_file(file);
        }
        file.close();
        cout << "Da ghi danh sach hoc sinh vao file " << filename << endl;
    }
    void load_from_file(const string &filename)
    {
        ifstream file(filename);
        if (!file.is_open())
        {
            cout << "Khong mo duoc file" << endl;
            return;
        }
        list.clear();
        string line;
        while (getline(file, line))
        {
            if (!line.empty())
            {
                Student st = Student::read_from_file(line);
                list.push_back(st);
            }
        }
        display();
        file.close();
        cout << "Da doc danh sach hoc sinh tu file " << filename << endl;
    }
};

int main()
{
    StudentManager manager;
    int choice;
    string filename = "students.txt";

    do
    {
        cout << "\n===== MENU =====\n";
        cout << "1. Them hoc sinh\n";
        cout << "2. Xem danh sach\n";
        cout << "3. Ghi ra file\n";
        cout << "4. Doc tu file\n";
        cout << "0. Thoat\n";
        cout << "Nhap lua chon: ";
        cin >> choice;

        switch (choice)
        {
        case 1:
            manager.add_student();
            break;
        case 2:
            manager.display();
            break;
        case 3:
            manager.save_to_file(filename);
            break;
        case 4:
            manager.load_from_file(filename);
            break;
        case 0:
            cout << "Thoat chuong trinh.\n";
            break;
        default:
            cout << "Lua chon khong hop le!\n";
        }
    } while (choice != 0);

    return 0;
}
