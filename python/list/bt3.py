#Tính tổng, trung bình cộng của list.
n = int(input())
list = []
for i in range(n):
    list.append(int(input()))

sum = 0
for i in range(n):
    sum += list[i]
print(sum, sum/n)