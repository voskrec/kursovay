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


