# Đếm số từ trong chuỗi.
def count_words(s: str):
    return len(s.split())

if __name__ == "__main__":
    s = input("Enter a string: ")
    print("Number of words:", count_words(s))