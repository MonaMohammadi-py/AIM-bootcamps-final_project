text = """
Welcome to Sepehr Tech Company
Founded in 2015, Tehran, Iran

General inquiries: info@sepehrtech.com
Phone: 021-88123456

Sales Department
Manager: Ali Rezaei
Email: ali.rezaei@sepehrtech.co.ir
Mobile: 09123456789

Our office is open from Saturday to Wednesday, 8:00 to 16:00.
Invalid examples: ali@@test, user@.com, 0912345
"""

emails = [
    "info@sepehrtech.com",
    "ali.rezaei@sepehrtech.co.ir"
]

phones = [
    "021-88123456",
    "09123456789"
]




def read_file(file_path):
    #when we entered the function main, move this error handling there. so this function can be just for reading the file
    try:
        with open(file_path, "r", encoding="utf-8", newline="") as file:
            content = file.read()

        return content

    except FileNotFoundError:
        print("File not found!")
        return None


def remove_contacts(text, emails, phones):

    for email in emails:
        text = text.replace(email, "")

    for phone in phones:
        text = text.replace(phone, "")

    return text


def write_file(file_path, content):

    with open(file_path, "w", encoding="utf-8", newline="") as file:
        file.write(content)


result = remove_contacts(text, emails, phones)

print(result)