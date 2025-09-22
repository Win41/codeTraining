#Tạo dictionary lưu tên & điểm số SV, in ra.
d ={}

n = int(input())
for i in range(n):
    name = input()
    score = float(input())
    d[name] = score

for key, value in d.items():
    print(key, value)