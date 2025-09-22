#Sắp xếp list tăng dần, giảm dần.
l = [5, 1, 8, 3, 2, 9]

asc = sorted(l)
print(asc)

desc = sorted(l, reverse=True)
print(desc)

l.sort()
print(l)

l.sort(reverse=True)
print(l)