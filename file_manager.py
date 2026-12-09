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

