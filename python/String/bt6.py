# Kiểm tra email hợp lệ (regex cơ bản).
import re
EMAIL_REGEX = re.compile(r'([a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+)')

def is_valid_email(email: str) -> bool:
    if email is None:
        return False
    return bool(EMAIL_REGEX.search(email)) 

if __name__ == "__main__":
    if __name__ == "__main__":
        tests = [
        "user@example.com",
        "user.name+tag@example.co.uk",
        "user_name@example-domain.com",
        "user@localhost",          # sai theo regex (không có TLD)
        "user@@example.com",       # sai
        "user@.com",               # sai
        "用户@例子.公司"            # quốc tế hóa -> không hợp với regex này
    ]

    for email in tests:
        if is_valid_email(email):
            print("The email address is valid.")
        else:
            print("The email address is not valid.")