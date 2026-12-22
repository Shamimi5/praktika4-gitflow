import random
import copy
import os

def is_ready(array: list[list[int]] | None) -> bool:
    """Проверяет, создан ли массив."""
    if array is None or not array:
        print("Сначала создайте массив (пункты 1 и 2).")
        return False
    return True


def show_array(array: list[list[int]] | None) -> None:
    """Выводит двумерный массив в виде отформатированной таблицы."""
    if not is_ready(array):
        return
    cols = len(array[0])
    print("\nМассив:")
    header = "      " + " ".join(f"{j:4d}" for j in range(cols))
    print(header)
    for i, row in enumerate(array):
        line = f"[{i:2d}]  " + " ".join(f"{v:4d}" for v in row)
        print(line)


def find_rows_with_ten(array: list[list[int]]) -> None:
    """Функция 16: Вывести номера строк, в которых есть хотя бы один элемент, равный 10."""
    if not is_ready(array):
        return
    found = [i + 1 for i, row in enumerate(array) if 10 in row]
    if found:
        print("Номера строк (нумерация с 1), содержащих элемент 10:", found)
    else:
        print("Строк, содержащих элемент 10, не найдено.")


def swap_first_last_cols(array: list[list[int]]) -> None:
    """Функция 19: Поменять местами первый и последний столбец."""
    if not is_ready(array):
        return
    cols = len(array[0])
    if cols < 2:
        print("В массиве меньше двух столбцов — обмен невозможен.")
        return
    working_array = copy.deepcopy(array)
    for row in working_array:
        row[0], row[-1] = row[-1], row[0]
    print("Первый и последний столбцы поменяны местами.")
    show_array(working_array)


def main_diagonal_sum(array: list[list[int]]) -> None:
    """Функция 23: Найти сумму всех элементов, расположенных на главной диагонали."""
    if not is_ready(array):
        return
    n = min(len(array), len(array[0]))
    diagonal_sum = sum(array[i][i] for i in range(n))
    print(f"Сумма элементов главной диагонали: {diagonal_sum}")


def replace_less_than_first_row_sum(array: list[list[int]]) -> None:
    """Функция 29: Заменить все элементы, меньшие суммы элементов первой строки, на эту сумму."""
    if not is_ready(array):
        return
    working_array = copy.deepcopy(array)
    first_sum = sum(working_array[0])
    print(f"Сумма элементов первой строки: {first_sum}")
    for i in range(len(working_array)):
        for j in range(len(working_array[0])):
            if working_array[i][j] < first_sum:
                working_array[i][j] = first_sum
    print("Все элементы, меньшие суммы первой строки, заменены на эту сумму.")
    show_array(working_array)


def sum_positive_in_nonzero_rows(array: list[list[int]]) -> None:
    """Функция 31: Сумма положительных элементов в строках, не содержащих нулевых элементов."""
    if not is_ready(array):
        return
    used_rows = [i + 1 for i, row in enumerate(array) if 0 not in row]
    total = sum(v for row in array if 0 not in row for v in row if v > 0)

    if used_rows:
        print("Строки без нулевых элементов (нумерация с 1):", used_rows)
    else:
        print("Строк без нулевых элементов нет.")
    print(f"Сумма положительных элементов в этих строках: {total}")


def input_size() -> tuple[int, int]:
    """Запрашивает у пользователя размеры массива."""
    try:
        r = int(input("Введите количество строк: "))
        c = int(input("Введите количество столбцов: "))
    except ValueError:
        print("Ошибка: размеры должны быть целыми числами.")
        return 0, 0
    if r <= 0 or c <= 0:
        print("Ошибка: размеры должны быть положительными.")
        return 0, 0
    print(f"Размер массива задан: {r} x {c}. Теперь создайте массив (пункт 2).")
    return r, c


def create_manual(rows: int, cols: int) -> list[list[int]]:
    """Заполняет массив вручную с клавиатуры."""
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
    print("Массив создан вручную.")
    return arr


def create_auto(rows: int, cols: int) -> list[list[int]]:
    """Заполняет массив случайными числами от -20 до 100."""
    print("Массив создан автоматически (случайные числа от -20 до 100).")
    return [[random.randint(-20, 100) for _ in range(cols)] for _ in range(rows)]


def create_array(rows: int, cols: int) -> list[list[int]] | None:
    """Подменю выбора способа создания массива."""
    if rows == 0 or cols == 0:
        print("Сначала введите размер массива (пункт 1).")
        return None
    while True:
        print("\nСоздание массива:")
        print("1. Вручную")
        print("2. Автоматически")
        print("3. Назад")
        choice = input("Выберите пункт: ").strip()
        if choice == "1":
            return create_manual(rows, cols)
        elif choice == "2":
            return create_auto(rows, cols)
        elif choice == "3":
            return None
        else:
            print("Неверный выбор.")


def functions_menu(array: list[list[int]]) -> None:
    """Меню выбора математических операций над массивом."""
    funcs = [
        ("16", "Вывести номера строк, в которых есть хотя бы один элемент, равный 10", lambda: find_rows_with_ten(array)),
        ("19", "Поменять местами первый и последний столбец", lambda: swap_first_last_cols(array)),
        ("23", "Найти сумму всех элементов, расположенных на главной диагонали", lambda: main_diagonal_sum(array)),
        ("29", "Заменить все элементы, меньшие суммы элементов первой строки, на эту сумму", lambda: replace_less_than_first_row_sum(array)),
        ("31", "Вычислить сумму положительных элементов в строках, не содержащих нулевых элементов", lambda: sum_positive_in_nonzero_rows(array)),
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


def save_array_to_file(array: list[list[int]] | None, filename: str = "array_report.txt") -> None:
    """Сохраняет текущий массив и его статистику в текстовый файл рядом со скриптом."""
    if not is_ready(array):
        return
    base_dir = os.path.dirname(os.path.abspath(__file__))
    filepath = os.path.join(base_dir, filename)
    flat = [v for row in array for v in row]
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(f"Размер массива: {len(array)} x {len(array[0])}\n")
        f.write(f"Минимальный элемент: {min(flat)}\n")
        f.write(f"Максимальный элемент: {max(flat)}\n")
        f.write(f"Сумма всех элементов: {sum(flat)}\n\n")
        f.write("Содержимое массива:\n")
        for row in array:
            f.write(" ".join(f"{v:4d}" for v in row) + "\n")
    print(f"Файл успешно сохранён по пути: {filepath}")


def main() -> None:
    rows, cols = 0, 0
    array = None

    while True:
        print("\n===== Главное меню =====")
        print("1. Ввод размера массива")
        print("2. Создание массива")
        print("3. Просмотр массива")
        print("4. Выполнение функций")
        print("5. Сохранить массив в файл")
        print("6. Выход")
        choice = input("Выберите пункт: ").strip()
        if choice == "1":
            rows, cols = input_size()
            array = None
        elif choice == "2":
            new_array = create_array(rows, cols)
            if new_array is not None:
                array = new_array
        elif choice == "3":
            show_array(array)
        elif choice == "4":
            if array is None:
                print("Сначала создайте массив (пункты 1 и 2).")
            else:
                functions_menu(array)
        elif choice == "5":
            save_array_to_file(array)
        elif choice == "6":
            print("Выход из программы.")
            break
        else:
            print("Неверный выбор. Повторите ввод.")

if __name__ == "__main__":
    main()