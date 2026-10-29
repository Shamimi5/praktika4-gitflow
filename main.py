import random

rows = 0
cols = 0
array = None

def func16():
    """Вывести номера строк, в которых есть хотя бы один элемент, равный 10."""
    if not is_ready():
        return
    found = []
    for i, row in enumerate(array):
        if 10 in row:
            found.append(i + 1)
    if found:
        print("Номера строк (нумерация с 1), содержащих элемент 10:", found)
    else:
        print("Строк, содержащих элемент 10, не найдено.")


def func19():
    """Поменять местами первый и последний столбец."""
    if not is_ready():
        return
    if cols < 2:
        print("В массиве меньше двух столбцов — обмен невозможен.")
        return
    for i in range(rows):
        array[i][0], array[i][cols - 1] = array[i][cols - 1], array[i][0]
    print("Первый и последний столбцы поменяны местами.")
    show_array()


def func23():
    """Найти сумму всех элементов, расположенных на главной диагонали."""
    if not is_ready():
        return
    n = min(rows, cols)
    s = sum(array[i][i] for i in range(n))
    print(f"Сумма элементов главной диагонали: {s}")


def func29():
    """Заменить все элементы, меньшие суммы элементов первой строки, на эту сумму."""
    if not is_ready():
        return
    first_sum = sum(array[0])
    print(f"Сумма элементов первой строки: {first_sum}")
    for i in range(rows):
        for j in range(cols):
            if array[i][j] < first_sum:
                array[i][j] = first_sum
    print("Все элементы, меньшие суммы первой строки, заменены на эту сумму.")
    show_array()


def func31():
    """Сумма положительных элементов в строках, не содержащих нулевых элементов."""
    if not is_ready():
        return
    total = 0
    used_rows = []
    for i, row in enumerate(array):
        if 0 in row:
            continue
        used_rows.append(i + 1)
        for v in row:
            if v > 0:
                total += v
    if used_rows:
        print("Строки без нулевых элементов (нумерация с 1):", used_rows)
    else:
        print("Строк без нулевых элементов нет.")
    print(f"Сумма положительных элементов в этих строках: {total}")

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
    funcs = [
        ("16", "Вывести номера строк, в которых есть хотя бы один элемент, равный 10", func16),
        ("19", "Поменять местами первый и последний столбец", func19),
        ("23", "Найти сумму всех элементов, расположенных на главной диагонали", func23),
        ("29", "Заменить все элементы, меньшие суммы элементов первой строки, на эту сумму", func29),
        ("31", "Вычислить сумму положительных элементов в строках, не содержащих нулевых элементов", func31),
    ]
    while True:
        print("\nФункции варианта 21:")
        for i, (num, desc, _) in enumerate(funcs, 1):
            print(f"{i}. Функция {num}: {desc}")
        print("6. Назад")
        choice = input("Выберите функцию: ").strip()
        if choice == "6":
            return
        if choice.isdigit() and 1 <= int(choice) <= 5:
            funcs[int(choice) - 1][2]()
            input("Нажмите Enter для возврата в меню функций...")
        else:
            print("Неверный выбор.")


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