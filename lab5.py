import re
import csv


def task1(file):
    with open(file, 'r', encoding='utf-8') as f:
        text1 = f.read()

    fig_pattern = r'Fig\.\s*\d+[a-zA-Z]*'
    fig = re.findall(fig_pattern, text1)

    four_letter_pattern = r'\b[A-Za-z]{4}\b'
    four_letter = re.findall(four_letter_pattern, text1)

    print("Задание 1")
    print("Fig.#: ", fig)
    print("\nСлова из 4 букв: ", four_letter)

def task2(file):
    with open(file, 'r', encoding='utf-8') as f:
        text2 = f.read()

    print("\nЗадание 2")

    font_styles = re.findall(r'font-style\s*:\s*([^;]+);', text2)
    print("Значения font-style:")
    for style in set(font_styles):
        print(f"{style.strip()}")
    print()

    font_weights = re.findall(r'font-weight\s*:\s*([^;]+);', text2)
    print("Значения font-weight:")
    for weight in set(font_weights):
        print(f"{weight.strip()}")
    print()

    font_families = re.findall(r"font-family\s*:\s*'([^']+)'", text2)
    print("Значения font-family:")
    for family in set(font_families):
        print(f"{family}")

def task3(file, output_csv="task3_output.csv"):
    with open(file, "r", encoding="utf-8") as f:
        text3 = f.read()

    ids = re.findall(r"\b\d{1,3}\b", text3)
    surnames = re.findall(r"\b([A-Z][a-zA-Z]+)\b", text3)
    emails = re.findall(r"\b([a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,})\b", text3)
    dates = re.findall(r"(\d{4}-\d{2}-\d{2})", text3)
    sites = re.findall(r"(https?://[^\s]+)", text3)

    rows = list(zip(ids, surnames, emails, dates, sites))

    with open(output_csv, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["ID", "Фамилия", "Email", "Дата регистрации", "Сайт"])
        writer.writerows(rows)

    print('\nЗадание 3: Таблица сохранена в файл "task3_output.csv"')
    return rows

if __name__ == "__main__":
    task1("task1-en.txt")
    task2("task2.html")
    task3("task3.txt", "task3_output.csv")