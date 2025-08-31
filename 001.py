from queue import Queue
import time
import random

# створюємо чергу заявок
queue = Queue()
request_id = 0

def generate_request():
    """Створює нову заявку та додає її до черги"""
    global request_id
    request_id += 1
    request = f"Заявка #{request_id}"
    queue.put(request)
    print(f"Створено {request}")

def process_request():
    """Обробляє заявку з черги"""
    if not queue.empty():
        request = queue.get()
        print(f"Обробка {request}")
        time.sleep(1)  # імітація часу обробки
    else:
        print("Черга порожня")

# головний цикл програми
try:
    while True:
        # випадково генеруємо заявки
        if random.random() < 0.7:
            generate_request()

        # обробляємо заявку
        process_request()

        time.sleep(0.5)  # пауза між кроками
except KeyboardInterrupt:
    print("Програму завершено користувачем")
