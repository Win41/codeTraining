#
def isPalindrome(s: int) -> bool:
    if s < 0:
        return False
    return str(s) == str(s)[::-1]


x = int(input())
print(isPalindrome(x))