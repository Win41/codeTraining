#Tìm SV có điểm cao nhất/thấp nhất.
d ={}

n = int(input())
for i in range(n):
    name = input()
    score = float(input())
    d[name] = score

max_name = max(d, key=d.get)
min_name = min(d, key=d.get)
print(max_name, d[max_name])
print(min_name, d[min_name])