# Tìm và thay thế 1 từ trong file.
def replace_word_in_file(word, new_word, filename = 'data.txt'):
    with open(filename, 'r', encoding = 'utf-8') as file:
        content = file.read()
        content = content.replace(word, new_word)

    with open(filename, 'w', encoding = 'utf-8') as file:
        file.write(content)

if __name__ == '__main__':
    replace_word_in_file('hello', 'hi', 'data.txt')