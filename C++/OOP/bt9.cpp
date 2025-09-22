// Class Book: nhập thông tin sách, quản lý danh sách sách bằng vector.

#include <iostream>
#include <vector>
#include <string>
#include <algorithm>
using namespace std;

class book
{
private:
    int id;
    string title;
    string author;
    int year;

public:
    book() : id(0), title(""), author(""), year(0) {}
    book(int id, string title, string author, int year)
    {
        this->id = id;
        this->title = title;
        this->author = author;
        this->year = year;
    }
    void input()
    {
        cout << "Nhập ID sách";
        cin >> id;
        cin.ignore();
        cout << "Nhap ten sach";
        getline(cin, title);
        cout << "Nhap ten tac gia";
        getline(cin, author);
        cout << "Nhap nam xuat ban";
        cin >> year;
    }
    void display() const
    {
        cout << "ID: " << id
             << " | Tieu de: " << title
             << " | Tac gia: " << author
             << " | Nam: " << year << endl;
    }
    int getID() const
    {
        return id;
    }
    string getTitle() const
    {
        return title;
    }
    string getAuthor() const
    {
        return author;
    }
    int getYear() const
    {
        return year;
    }
    int setID(int id)
    {
        this->id = id;
        return id;
    }
    string setTitle(string title)
    {
        this->title = title;
        return title;
    }
    string setAuthor(string author)
    {
        this->author = author;
        return author;
    }
    int setYear(int year)
    {
        this->year = year;
        return year;
    }
};
class managerBook
{
private:
    vector<book> books;

public:
    void addBook()
    {
        book b;
        b.input();
        books.push_back(b);
    }
    void displayAllBook() const
    {
        if (books.empty())
        {
            cout << "Danh sach sach rong" << endl;
            return;
        }
        cout << "Danh sach sach" << endl;
        for (auto b : books)
        {
            b.display();
        }
    }
    void searchBookID(int id) const
    {
        bool found = false;
        for (const auto &b : books)
        {
            if (b.getID() == id)
            {
                b.display();
                found = true;
                break;
            }
        }
        if (!found)
            cout << "Khong tim thay sach" << endl;
    }
    void searchBookTitle(string title) const
    {
        bool found = false;
        for (const auto &b : books)
        {
            if (b.getTitle() == title)
            {
                b.display();
                found = true;
                break;
            }
        }
        if (!found)
            cout << "Khong tim thay sach" << endl;
    }
    void removeBookId(int id)
    {
        auto it = remove_if(books.begin(), books.end(), [id](const book &b)
                            { return b.getID() == id; });
        if (it != books.end())
        {
            books.erase(it, books.end());
            cout << "Da xoa sach co ID " << id << endl;
        }
        else
            cout << "Khong tim thay sach" << endl;
    }
    void sortByYear()
    {
        sort(books.begin(), books.end(), [](const book &a, const book &b)
             { return a.getYear() < b.getYear(); });
        cout << "Danh sach đã sap xep theo nam" << endl;
    }
    void editBook(int id)
    {
        bool found = false;
        for (auto &b : books)
        {
            if (b.getID() == id)
            {
                // b.input();
                // cout << "Da sua sach co ID " << id << endl;
                // return;
                found = true;
                cout << "Nhap thong tin sach moi" << endl;
                int newId, newYear;
                string newTitle, newAuthor;

                cout << "Nhap ID moi: ";
                cin >> newId;
                cout << "Nhap ten sach moi: ";
                cin.ignore();
                getline(cin, newTitle);
                cout << "Nhap ten tac gia moi: ";
                getline(cin, newAuthor);
                cout << "Nhap nam xuat ban moi: ";
                cin >> newYear;
                b.setID(newId);
                b.setTitle(newTitle);
                b.setAuthor(newAuthor);
                b.setYear(newYear);
                cout << "Da sua sach co ID " << id << endl;
                break;
            }
        }
        if (!found)
            cout << "Khong tim thay sach" << endl;
    }
};
int main()
{
    managerBook manager;
    int choice;
    do
    {
        cout << "1. Them sach" << endl;
        cout << "2. Tim kiem sach theo ID" << endl;
        cout << "3. Tim kiem sach theo ten sach" << endl;
        cout << "4. Xoa sach theo ID" << endl;
        cout << "5. Sua sach theo ID" << endl;
        cout << "6. Sap xep sach theo nam xuat ban" << endl;
        cout << "7. Hien thi danh sach sach" << endl;
        cout << "0. Thoat" << endl;
        cout << "Nhap lua chon: ";
        cin >> choice;
        cin.ignore();
        switch (choice)
        {
        case 1:
        {
            manager.addBook();
            break;
        }
        case 2:
        {
            int id;
            cout << "Nhap ID sach can tim: ";
            cin >> id;
            manager.searchBookID(id);
            break;
        }
        case 3:
        {
            string title;
            cout << "Nhap ten sach can tim: ";
            cin.ignore();
            getline(cin, title);
            manager.searchBookTitle(title);
            break;
        }
        case 4:
        {
            int id;
            cout << "Nhap ID sach can xoa: ";
            cin >> id;
            manager.removeBookId(id);
            break;
        }
        case 5:
        {
            int id;
            cout << "Nhap ID sach can sua: ";
            cin >> id;
            manager.editBook(id);
            break;
        }
        case 6:
        {
            manager.sortByYear();
            break;
        }
        case 7:
        {
            manager.displayAllBook();
            break;
        }
        case 0:
        {
            break;
        }
        default:
        {
            cout << "Lua chon khong hop le" << endl;
        }
        }
    } while (choice != 0);
    return 0;
}