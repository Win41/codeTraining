// Class Matrix: nhập ma trận, cộng và nhân 2 ma trận (operator overloading).

#include <iostream>
#include <vector>
using namespace std;
class Matrix
{
private:
    int row, col;
    vector<vector<int>> data;

public:
    Matrix(int r = 0, int c = 0) : row(r), col(c)
    {
        data.assign(row, vector<int>(col, 0));
    }
    void input()
    {
        cout << "Nhap so hang: ";
        cin >> row;
        cout << "Nhap so cot: ";
        cin >> col;
        data.assign(row, vector<int>(col, 0));
        for (int i = 0; i < row; i++)
            for (int j = 0; j < col; j++)
                cin >> data[i][j];
    }
    void display()
    {
        for (int i = 0; i < row; i++)
        {
            for (int j = 0; j < col; j++)
                cout << data[i][j] << " ";
            cout << endl;
        }
    }
    int get_row() const
    {
        return row;
    }
    int get_col() const
    {
        return col;
    }
    Matrix operator+(const Matrix &other)
    {
        if (row != other.row || col != other.col)
            throw runtime_error("Khong the cong hai ma tran khac nhau!");
        Matrix result(row, col);
        for (int i = 0; i < row; i++)
            for (int j = 0; j < col; j++)
                result.data[i][j] = data[i][j] + other.data[i][j];
        return result;
    }
    Matrix operator*(const Matrix &m)
    {
        if (col != m.row)
            throw runtime_error("Khong the nhan: so cot A != so hang B!");
        Matrix result(row, m.col);
        for (int i = 0; i < row; i++)
            for (int j = 0; j < m.col; j++)
            {
                result.data[i][j] = 0;
                for (int k = 0; k < col; k++)
                    result.data[i][j] += data[i][k] * m.data[k][j];
            }
        return result;
    }
};
int main()
{
    Matrix A, B;

    cout << "Nhap ma tran A:\n";
    A.input();
    cout << "Nhap ma tran B:\n";
    B.input();
    cout << "Ma tran A:\n";
    A.display();
    cout << "Ma tran B:\n";
    B.display();
    try
    {
        cout << "Ma tran A + B:\n";
        Matrix C = A + B;
        C.display();
    }
    catch (const std::exception &e)
    {
        std::cerr << e.what() << '\n';
    }
    try
    {
        Matrix D = A * B;
        cout << "Ma tran A * B:\n";
        D.display();
    }
    catch (const std::exception &e)
    {
        std::cerr << e.what() << '\n';
    }
    return 0;
}