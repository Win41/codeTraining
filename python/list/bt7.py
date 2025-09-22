
# Xóa phần tử trùng lặp trong list.
l = [1, 2, 2, 2, 5, 6, 7, 8, 9, 10]

unique_list = list(dict.fromkeys(l))
unique_list2 = []

for i in l:
    if i not in unique_list2:
        unique_list2.append(i)

l = list(set(l))

print(l)
print(unique_list)
print(unique_list2)