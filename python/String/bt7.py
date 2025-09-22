# Thay thế 1 từ trong chuỗi bằng từ khác.

def replace_word(s: str, old_word: str, new_word: str) -> str:
    return s.replace(old_word, new_word)

if __name__ == "__main__":
    s = input("Enter a string: ")
    old_word = input("Enter the word to replace: ")
    new_word = input("Enter the new word: ")
    print("Replaced string:", replace_word(s, old_word, new_word))