from collections import deque

def is_palindrome(text: str) -> bool:
    text = text.replace(" ", "").lower()
    char_deque = deque(text)

    while len(char_deque) > 1:
        if char_deque.popleft() != char_deque.pop():
            return False

    return True