def is_palindrome(text):
    text = text.lower()
    text = text.replace(" ", "")
    return text == text[::-1]

word = input("Enter a palindrome word: ")
if is_palindrome(word):
    print(f"'{word}' is a palindrome")
else:
    print(f"'{word}' is not a palindrome")