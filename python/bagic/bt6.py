#Tìm ước chung lớn nhất (UCLN) và bội chung nhỏ nhất (BCNN) của 2 số.
import math
def ucln(a, b) -> int:
    return math.gcd(a, b)
def bcnn(a, b) -> int:
    return math.lcm(a, b)
    #return a * b // ucln(a, b)

x = int(input())
y = int(input())
print(ucln(x, y))
print(bcnn(x, y))
