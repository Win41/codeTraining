#Cập nhật điểm cho 1 SV.
d ={}

n = int(input())
for i in range(n):
    name = input()
    score = float(input())
    d[name] = score
for key, value in d.items():
    print(key, value)

check = input()
if check in d:
    d[check] = float(input())
    for key, value in d.items():
        print(key, value)
else: 
    print("Not found")

