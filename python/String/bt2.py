# Đếm số từ trong chuỗi.
def count_characters(s: str):
    lowerCare = 0
    upperCare = 0
    digits = 0 
    
    for char in s:
        if char.islower():
            lowerCare += 1
        elif char.isupper():
            upperCare += 1
        elif char.isdigit():
            digits += 1
    return lowerCare, upperCare, digits

if __name__ == "__main__":
    s = input("Enter a string: ")
    lowerCare, upperCare, digits = count_characters(s)
    print("Lowercase characters:", lowerCare)
    print("Uppercase characters:", upperCare)
    print("Digits:", digits)