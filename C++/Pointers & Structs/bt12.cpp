// Viết hàm cấp phát động ma trận n × m và in ra.
#include <iostream>
using namespace std;

int **createMatrix(int n, int m)
{
    if (n <= 0 || m <= 0)
        return nullptr;
    int **matrix = new int *[n];
    int value = 1;
    for (int i = 0; i < n; i++)
    {
        matrix[i] = new int[m];
        for (int j = 0; j < m; j++)
        {
            matrix[i][j] = value++;
        }
    }
    return matrix;
}

void printMatrix(int **matrix, int n, int m)
{
    for (int i = 0; i < n; i++)
    {
        for (int j = 0; j < m; j++)
        {
            cout << matrix[i][j] << " ";
        }
        cout << endl;
    }
}
void freeMatrix(int **matrix, int n)
{
    for (int i = 0; i < n; i++)
    {
        delete[] matrix[i];
    }
    delete[] matrix;
}
int main()
{
    int m, n;
    cin >> m >> n;
    int **matrix = createMatrix(m, n);
    printMatrix(matrix, m, n);
    freeMatrix(matrix, m);
    return 0;
}