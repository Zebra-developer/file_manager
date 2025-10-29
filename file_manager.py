from datetime import datetime

def main():
    filename = input('Введите имя файла, с которым хотите работать: ')
    mode = input('Укажите режим работы (r - чтение, w - запись, a - добавление): ').strip()

    if mode not in ('r', 'w', 'a'):
        print('Некорректный режим. Используйте только r, w или a.')
        return

    try:
        if mode == 'r':
            with open(filename, 'r', encoding='utf-8') as f:
                print('\nСодержимое файла:')
                print(f.read())
        else:
            count = int(input('Введите количество строк для записи: '))
            with open(filename, mode, encoding='utf-8') as f:
                for i in range(count):
                    user_input = input(f'Строка {i+1}: ') + '\n'
                    f.write(user_input)
            print('✅ Запись успешно завершена!')

        # лог успешного действия
        with open('log.txt', 'a', encoding='utf-8') as log:
            log.write(f"[{datetime.now()}] Успешная операция ({mode}) с файлом: {filename}\n")

    except FileNotFoundError:
        print('⚠️ Файл не найден!')
        with open('log.txt', 'a', encoding='utf-8') as log:
            log.write(f"[{datetime.now()}] Ошибка: несуществующий файл - {filename}\n")

    except Exception as e:
        print(f'❌ Произошла ошибка: {e}')
        with open('log.txt', 'a', encoding='utf-8') as log:
            log.write(f"[{datetime.now()}] Общая ошибка ({type(e).__name__}): {e} | файл: {filename}\n")

    finally:
        print('Готово!')


if __name__ == "__main__":
    main()