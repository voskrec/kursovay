"""Консольный файловый менеджер.

Программа показывает меню и позволяет работать с файлами и папками:
просмотр, переход, создание папки, копирование,
перемещение / переименование и удаление.

Запуск: python file_manager.py
"""
import os      # работа с путями, папками и файлами
import shutil  # копирование, перемещение и удаление папок


def show_files():
    """Выводит содержимое текущей папки."""
    current_dir = os.getcwd()  # путь к текущей папке
    print(f"\nТекущая папка: {current_dir}")
    print("-" * 40)

    items = os.listdir(current_dir)  # список имён файлов и папок
    if not items:
        print("Папка пуста.")
        return

    for item in items:
        if os.path.isdir(item):
            # Для папок размер не выводим
            print(f"[ПАПКА] {item}")
        else:
            # Для файлов показываем размер в байтах
            size = os.path.getsize(item)
            print(f"[ФАЙЛ]  {item} ({size} байт)")
    print("-" * 40)


def change_directory():
    """Переход в другую папку."""
    path = input("Введите путь или имя папки (.. чтобы вернуться назад): ").strip()
    try:
        os.chdir(path)  # меняем текущую папку
        print(f"Перешли в: {os.getcwd()}")
    except FileNotFoundError:
        print("Ошибка: такой папки не существует.")
    except NotADirectoryError:
        print("Ошибка: это файл, а не папка.")
    except PermissionError:
        print("Ошибка: нет прав доступа к этой папке.")


def create_folder():
    """Создание новой папки."""
    name = input("Введите название новой папки: ").strip()
    # Пустое имя папки создать нельзя
    if not name:
        print("Имя не может быть пустым.")
        return
    try:
        os.mkdir(name)  # создаём папку
        print(f"Папка '{name}' создана.")
    except FileExistsError:
        print("Ошибка: папка с таким именем уже есть.")


def copy_item():
    """Копирование файла или папки."""
    src = input("Что копируем (имя файла или папки): ").strip()  # откуда
    dst = input("Куда копируем (новое имя или путь): ").strip()  # куда
    if os.path.exists(dst):
        print("Ошибка: такой файл или папка уже есть.")
        return
    try:
        if os.path.isdir(src):
            # Папку копируем целиком вместе с содержимым
            shutil.copytree(src, dst)
            print(f"Папка '{src}' скопирована в '{dst}'.")
        elif os.path.isfile(src):
            # Файл копируем вместе с датой изменения
            shutil.copy2(src, dst)
            print(f"Файл '{src}' скопирован в '{dst}'.")
        else:
            print("Ошибка: исходный файл или папка не найдены.")
    except FileExistsError:
        print("Ошибка: папка назначения уже существует.")
    except Exception as e:
        # Любая другая ошибка, например нет прав доступа
        print(f"Не удалось скопировать: {e}")


def move_item():
    """Перемещение или переименование."""
    src = input("Что перемещаем/переименовываем: ").strip()  # откуда
    dst = input("Куда перемещаем (или новое имя): ").strip()  # куда

    # Сначала проверяем, что исходный файл или папка существует
    if not os.path.exists(src):
        print("Ошибка: файл или папка не найдены.")
        return

    try:
        # Перемещение в другую папку или переименование (если папка та же)
        shutil.move(src, dst)
        print(f"Успешно перемещено в '{dst}'.")
    except Exception as e:
        print(f"Ошибка при перемещении: {e}")


def delete_item():
    """Удаление файла или папки."""
    target = input("Что удалить (имя файла или папки): ").strip()

    # Проверяем, что то, что хотим удалить, существует
    if not os.path.exists(target):
        print("Ошибка: такого файла или папки нет.")
        return

    # Спрашиваем подтверждение, чтобы не удалить случайно
    confirm = input(f"Точно удалить '{target}'? (да/нет): ").strip().lower()
    if confirm != "да":
        print("Удаление отменено.")
        return

    try:
        if os.path.isdir(target):
            # Удаляем папку вместе со всем содержимым
            shutil.rmtree(target)
            print(f"Папка '{target}' удалена.")
        else:
            os.remove(target)  # удаляем файл
            print(f"Файл '{target}' удален.")
    except PermissionError:
        print("Ошибка: нет прав для удаления (возможно, файл открыт в другой программе).")
    except Exception as e:
        print(f"Ошибка при удалении: {e}")


def main():
    """Главная функция: показывает меню и запускает выбранное действие."""
    # Цикл работает, пока пользователь не выберет пункт 0
    while True:
        print("\n=== ФАЙЛОВЫЙ МЕНЕДЖЕР ===")
        print("1. Показать файлы в текущей папке")
        print("2. Перейти в другую папку")
        print("3. Создать папку")
        print("4. Копировать файл или папку")
        print("5. Переместить / переименовать")
        print("6. Удалить файл или папку")
        print("0. Выход")

        choice = input("\nВыберите действие: ").strip()

        # Вызываем функцию, которая соответствует выбранному пункту
        if choice == "1":
            show_files()
        elif choice == "2":
            change_directory()
        elif choice == "3":
            create_folder()
        elif choice == "4":
            copy_item()
        elif choice == "5":
            move_item()
        elif choice == "6":
            delete_item()
        elif choice == "0":
            print("Выход из программы.")
            break
        else:
            print("Неизвестная команда, введите цифру от 0 до 6.")


# Запускаем меню только если файл запущен напрямую
if __name__ == "__main__":
    main()
