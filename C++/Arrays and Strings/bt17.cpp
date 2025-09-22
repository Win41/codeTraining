
#include <iostream>
#include <string>
#include <set>
#include <cctype>
using namespace std;

/*************  ✨ Windsurf Command ⭐  *************/
/**
 * @brief Checks if a given string is a pangram (a sentence that uses all the
 * letters of the alphabet at least once)
 *
 * @param s The given string
 *
 * @return true if the string is a pangram, false otherwise
 */
/*******  8646dcc0-7d8a-446f-a0e4-55902c7f7a34  *******/
bool isPangram(string s)
{
    set<char> letters;
    for (char c : s)
    {
        if (isalpha(c))
        {
            letters.insert(tolower(c));
        }
    }
    return letters.size() == 26;
}
int main()
{
    string s;
    getline(cin, s);

    if (isPangram(s))
    {
        cout << "YES";
    }
    else
    {
        cout << "NO";
    }
    return 0;
}