# Đếm số dòng, từ, ký tự trong file.
def count_line(filename = 'data.txt'):
    lines = 0
    words = 0
    chars = 0

    with open(filename, 'r', encoding = 'utf-8') as file:
        for line in file:
            lines += 1
            words += len(line.split())
            chars += len(line)

    return lines, words, chars

print(count_line('data.txt'))