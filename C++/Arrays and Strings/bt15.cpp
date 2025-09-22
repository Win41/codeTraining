// Hợp & giao của 2 mảng.
#include <iostream>
#include <set>
using namespace std;
int main()
{
    int n, m;
    cin >> n >> m;
    int a[n], b[m];
    for (int i = 0; i < n; i++)
    {
        cin >> a[i];
    }
    for (int i = 0; i < m; i++)
    {
        cin >> b[i];
    }

    set<int> s;
    for (int i = 0; i < n; i++)
    {
        s.insert(a[i]);
    }
    for (int i = 0; i < m; i++)
    {
        s.insert(b[i]);
    }
    for (auto x : s)
    {
        cout << x << " ";
    }
    cout << endl;

    set<int> sGiao;
    for (int i = 0; i < n; i++)
    {
        for (int j = 0; j < m; j++)
        {
            if (a[i] == b[j])
            {
                sGiao.insert(a[i]);
            }
        }
    }
    for (auto x : sGiao)
    {
        cout << x << " ";
    }
    cout << endl;

    return 0;
}