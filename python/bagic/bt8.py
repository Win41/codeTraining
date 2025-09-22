#Tính tổng các chữ số của số n.
n = int(input())
s = 0
while n > 0:
    s += n % 10
    n = n // 10
print(s, end = " ") 