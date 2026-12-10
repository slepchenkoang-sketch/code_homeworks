# Задание 1

numbers = [12, 25, 38, 41, 59]

with open("Numbers.txt", "w") as f:
    f.write(",".join(str(n) for n in numbers))

# проверяю, что файл создан и что в нём записано
with open("Numbers.txt", "r") as f:
    print("Содержимое Numbers.txt:", f.read())


# Задание 2

books = [
    ["Книги", "Автор", "Год выпуска"],
    ["Мастер и Маргарита", "Михаил Булгаков", "1967"],
    ["Преступление и наказание", "Фёдор Достоевский", "1866"],
    ["1984", "Джордж Оруэлл", "1949"],
]

with open("Books.csv", "w", encoding="utf-8") as f:
    for line in books:
        f.write(",".join(line) + "\n")

print("\nСодержимое Books.csv:")
with open("Books.csv", "r", encoding="utf-8") as f:
    for line in f:
        print(line.strip())


# Задание 3

title = input("\nНазвание книги: ")
author = input("Автор: ")
year = input("Год выпуска: ")

with open("Books.csv", "a", encoding="utf-8") as f:
    f.write(title + "," + author + "," + year + "\n")

print("\nОбновлённый Books.csv:")
with open("Books.csv", "r", encoding="utf-8") as f:
    for line in f:
        print(line.strip())
