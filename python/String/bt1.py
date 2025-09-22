# Kiểm tra chuỗi Palindrome.
def is_palindrome(s: str) -> bool:
    s = s.replace(" ", "").lower()
    return s == s[::-1]

n = input("Enter a string: ")

if is_palindrome(n):
    print("The string is a palindrome.")
else:
    print("The string is not a palindrome.")