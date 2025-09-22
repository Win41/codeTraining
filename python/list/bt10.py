# Gộp 2 list thành một list duy nhất (không trùng).
l1 = [1, 2, 3, 4, 5]
l2 = [4, 5, 6, 7, 8]

result = list(set(l1) | set(l2))
print(result)

result = list(set(l1).union(l2))
print(result)

result = l1 + l2
result = list(set(result))
print(result)

result = list(dict.fromkeys(l1 + l2))
print(result)

result = list(set(l1) | set(l2))
print(result)

result = []
for i in l1+l2 : 
    if i not in result:
        result.append(i)
print(result)

result = []
for i in l1:
    if i not in result:
        result.append(i)
for i in l2:
    if i not in result:
        result.append(i)
print(result)

