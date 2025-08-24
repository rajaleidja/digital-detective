import json
import os
from src.config import RESET, GREEN

def save_result(filename, data):
    # Убедитесь, что папка 'data' существует
    if not os.path.exists('data'):
        os.makedirs('data')

    base_name, ext = os.path.splitext(filename)
    counter = 1

    # Создаём полный путь к файлу в папке 'data'
    filepath = os.path.join('data', filename)

    while os.path.exists(filepath):
        # Если файл существует, добавляем номер к имени файла
        filepath = os.path.join('data', f"{base_name}_{counter}{ext}")
        counter += 1

    with open(filepath, "w", encoding="utf-8") as file:
        if isinstance(data, dict):
            file.write(json.dumps(data, indent=4, ensure_ascii=False))  # Записываем как JSON
        else:
            file.write(data)  # Записываем строку как есть

    print(f"{GREEN}[+] Data is written into {filepath}{RESET}")  # Уведомление с цветом
