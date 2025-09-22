# Viết hàm tính UCLN & BCNN.
def ucln(a, b):
    while a != 0:
        a, b = b % a, a
        
    return abs(b)

def bcnn(a, b)-> int:
    return abs(a * b) // ucln(a, b)

print(ucln(10, 20))
print(bcnn(10, 20))