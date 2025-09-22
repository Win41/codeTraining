#Kiểm tra số nhập vào có phải số nguyên tố không.
def isPrime(n: int) -> bool:
    if n < 2:
        return False
    if n in (2 ,3):
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    i = 5
    limit = int(n ** 0.5)
    while i <= limit:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True

try:
    x = int(input())
    print(f"{x} la so nguyen to" if isPrime(x) else f"{x} khong la so nguyen to")
except:
    print("Nhap khong hop le")
