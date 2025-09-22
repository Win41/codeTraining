// Nhập chuỗi và đếm số ký tự nguyên âm, phụ âm.
#include <iostream>
using namespace std;
int main()
{
    string s;
    getline(cin, s);

    string vowel = "aeiouAEIOU";
    int countVowels = 0, countConsonants = 0;
    for (char c : s)
    {
        if (isalpha((unsigned)c))
        {
            if (vowel.find(c) != string::npos)
            {
                countVowels++;
            }
            else
            {
                countConsonants++;
            }
        }
    }
    cout << "Vowels: " << countVowels << endl;
    cout << "Consonants: " << countConsonants << endl;
    return 0;
}