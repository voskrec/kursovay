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


