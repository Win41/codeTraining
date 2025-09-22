# Đảo ngược list (reverse).
n = int(input())
list = []
for i in range(n):
    list.append(int(input()))

list.reverse()

reversed_list = list[::-1]
reversed_list = list(reversed(list))

print(list)

