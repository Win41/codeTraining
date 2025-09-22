# Tìm từ dài nhất trong chuỗi.
def longest_word(s: str) -> str:
    return max(s.split(), key=len)

if __name__ == "__main__":
    s = input("Enter a string: ")
    print("Longest word:", longest_word(s))
    print("Longest word:", len(longest_word(s)))