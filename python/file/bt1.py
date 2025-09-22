# Ghi danh sách số nguyên vào file.
def write_list_to_file(list, filename = 'data.txt'):
    with open(filename, 'w', encoding = 'utf-8') as file:
        for item in list:
            file.write(str(item) + '\n')

#Đọc file văn bản và in nội dung.
def read_file(filename = 'data.txt'):
    with open(filename, 'r', encoding = 'utf-8') as file:
        print(file.read())

# Chương trình chính.
list = [1, 2, 3, 4, 5]
write_list_to_file(list)
read_file('data.txt')