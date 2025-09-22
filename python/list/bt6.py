# Đếm số lần xuất hiện của 1 phần tử.
n = int(input())
list = [1, 2, 2, 2, 5, 6, 7, 8, 9, 10]

count = 0
for i in range(len(list)):
    if list[i] == n:
        count += 1
print(count)