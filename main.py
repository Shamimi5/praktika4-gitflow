import random

rows = 0
cols = 0
array = None


def is_ready():
    if array is None:
        print("Сначала создайте массив (пункты 1 и 2).")
        return False
    return True


def input_size():
    global rows, cols, array
    try:
        r = int(input("Введите количество строк: "))
        c = int(input("Введите количество столбцов: "))
    except ValueError:
        print("Ошибка: размеры должны быть целыми числами.")
        return
    if r <= 0 or c <= 0:
        print("Ошибка: размеры должны быть положительными.")
        return
    rows, cols = r, c
    array = None
    print(f"Размер массива задан: {rows} x {cols}. Теперь создайте массив (пункт 2).")


def create_array():
    if rows == 0 or cols == 0:
        print("Сначала введите размер массива (пункт 1).")
        return
    while True:
        print("\nСоздание массива:")
        print("1. Вручную")
        print("2. Автоматически")
        print("3. Назад")
        choice = input("Выберите пункт: ").strip()
        if choice == "1":
            create_manual()
            return
        elif choice == "2":
            create_auto()
            return
        elif choice == "3":
            return
        else:
            print("Неверный выбор.")

def create_manual():
    global array
    arr = []
    for i in range(rows):
        row = []
        for j in range(cols):
            while True:
                try:
                    v = int(input(f"Элемент [{i}][{j}]: "))
                    break
                except ValueError:
                    print("Ошибка: введите целое число.")
            row.append(v)
        arr.append(row)
    array = arr
    print("Массив создан вручную.")
    
def create_auto():
    global array
    array = [[random.randint(0, 100) for _ in range(cols)] for _ in range(rows)]
    print("Массив создан автоматически (случайные числа от 0 до 100).")

def show_array():
    if not is_ready():
        return
    print("\nМассив:")
    header = "      " + " ".join(f"{j:4d}" for j in range(cols))
    print(header)
    for i, row in enumerate(array):
        line = f"[{i:2d}]  " + " ".join(f"{v:4d}" for v in row)
        print(line)


def functions_menu():
    print("[заглушка] Меню функций будет реализовано позже.")


def main():
    while True:
        print("\n===== Главное меню =====")
        print("1. Ввод размера массива")
        print("2. Создание массива")
        print("3. Просмотр массива")
        print("4. Выполнение функций")
        print("5. Выход")
        choice = input("Выберите пункт: ").strip()
        if choice == "1":
            input_size()
        elif choice == "2":
            create_array()
        elif choice == "3":
            show_array()
        elif choice == "4":
            if array is None:
                print("Сначала создайте массив (пункты 1 и 2).")
            else:
                functions_menu()
        elif choice == "5":
            print("Выход из программы.")
            break
        else:
            print("Неверный выбор. Повторите ввод.")


if __name__ == "__main__":
    main()