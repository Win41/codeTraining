# Viết hàm truyền list → trả về list đã sắp xếp.

def sap_xep(list):
    list.sort()
    return list

list = [1, 2, 3, 5, 4]
print(sap_xep(list))