# Đảo ngược chuỗi.
def reverse_string(s: str) -> str:
    return s[::-1]

def reverse_string2(s: str) -> str:
    return ''.join(reversed(s))

def reverse_string3(s: str) -> str:
    result = ""
    for char in s:
        result = char + result
    return result

if __name__ == "__main__":
    s = input("Enter a string: ")
    print("Reversed string:", reverse_string(s))
    print("Reversed string:", reverse_string2(s))
    print("Reversed string:", reverse_string3(s))