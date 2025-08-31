from collections import deque

def is_palindrome(text: str) -> bool:
    # Прибираємо пробіли та переводимо в нижній регістр
    cleaned = ''.join(ch.lower() for ch in text if ch.isalnum())
    
    # Створюємо двосторонню чергу
    d = deque(cleaned)
    
    # Порівнюємо символи з обох кінців
    while len(d) > 1:
        if d.popleft() != d.pop():
            return False
    return True

# Приклади перевірки
print(is_palindrome("А роза упала на лапу Азора"))   # True
print(is_palindrome("Казак"))                        # True
print(is_palindrome("Python"))                       # False
