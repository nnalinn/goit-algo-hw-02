from queue import Queue

queue = Queue()


def generate_request():
    request = "Нова заявка"
    queue.put(request)
    print("Заявку додано до черги")


def process_request():
    if not queue.empty():
        request = queue.get()
        print(f"Обробка: {request}")
    else:
        print("Черга пуста")


while True:
    generate_request()
    process_request()

    answer = input("Продовжити? (y/n): ")

    if answer.lower() == "n":
        break