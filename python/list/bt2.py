#Tìm phần tử lớn nhất, nhỏ nhất trong list.
n = int(input())
list = []
for i in range(n):
    list.append(int(input()))

min = list[0]
max = list[0]
for i in range(n):
    if list[i] < min:
        min = list[i]
    if list[i] > max:
        max = list[i]

print(min, max)