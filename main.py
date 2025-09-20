import keyboard
import time

def autotype(text, interval_seconds):
    """
    Автоматически вводит указанный текст каждую заданную секунду.

    Аргументы:
    - text: строка текста, которую нужно вводить
    - interval_seconds: промежуток времени между каждым введением текста (в секундах)
    """
    try:
        print(f"Печатаю '{text}' каждые {interval_seconds} секунд...")
        while True:
            keyboard.write(text)
            keyboard.press_and_release('enter')
            time.sleep(interval_seconds)
    except KeyboardInterrupt:
        pass
    finally:
        print("Прерывание выполнено.")

def main():
    text_to_type = input("Введите текст, который хотите автоматически вводить: ")
    interval_in_seconds = float(input("Введите интервал между вводами (в секундах): "))

    # Начинаем автоматическое введение текста
    autotype(text_to_type, interval_in_seconds)

if __name__ == "__main__":
    main()
