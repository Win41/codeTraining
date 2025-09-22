# Viết hàm tính giai thừa (đệ quy).

def giaiThua(n):
    if n == 0:
        return 1
    else:
        return n * giaiThua(n - 1)
    
print(giaiThua(5))