#Giải phương trình bậc 2: ax² + bx + c = 0.
import math

def solve_quadratic(a, b, c):
    if a == 0:
        if b == 0:
            if c == 0:
                return "Phuong trinh vo so nghiem"
            else:
                return "Phuong trinh vo nghiem"
        else:
            return -c / b
    else:
        delta = b ** 2 - 4 * a * c
        if delta < 0:
            return "Phuong trinh vo nghiem"
        elif delta == 0:
            return -b / (2 * a)
        else:
            return (-b + math.sqrt(delta)) / (2 * a), (-b - math.sqrt(delta)) / (2 * a)

a = int(input())
b = int(input())
c = int(input())
print(solve_quadratic(a, b, c))