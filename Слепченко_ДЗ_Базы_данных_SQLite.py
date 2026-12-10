import sqlite3

DB_NAME = "books.db"

con = sqlite3.connect(DB_NAME)
con.execute("PRAGMA foreign_keys = ON;")  # включаем проверку внешних ключей в SQLite
cur = con.cursor()



# Задание 1. Создаём и наполняем базу данных

def create_tables():
    cur.execute("""
        CREATE TABLE IF NOT EXISTS Authors (
            id          BIGINT PRIMARY KEY,
            First_Name  VARCHAR(50) NOT NULL,
            Last_Name   VARCHAR(50) NOT NULL,
            Birth_Year  INT NOT NULL,
            Death_Year  INT NULL,
            Bio         TEXT NULL
        );
    """)
    cur.execute("""
        CREATE TABLE IF NOT EXISTS Books (
            id              BIGINT PRIMARY KEY,
            Title           VARCHAR(255) NOT NULL,
            Published_Date  INT NULL,
            Author_id       BIGINT NOT NULL,
            FOREIGN KEY (Author_id) REFERENCES Authors(id)
        );
    """)
    con.commit()


def fill_tables(): #вписываем все необходимые данные о книгах и авторах
    authors = [
        (1, "Александр", "Пушкин", 1799, 1837,
         "Русский поэт, драматург и прозаик, основоположник современного русского литературного языка."),
        (2, "Сергей", "Довлатов", 1941, 1990,
         "Русский и советский писатель, журналист"),
        (3, "Фёдор", "Достоевский", 1821, 1881,
         "Русский писатель, мастер психологического романа."),
        (4, "Габриэль Гарсия", "Маркес", 1927, 2014,
         "Колумбийский писатель-прозаик, журналист, политический деятель и лауреат Нобелевской премии"),
        (5, "Михаил", "Булгаков", 1891, 1940,
         "Русский писатель и драматург, автор романа «Мастер и Маргарита»."),
        (6, "Стивен", "Кинг", 1947, None,
         "Американский писатель, автор множества романов в жанрах ужасов и фантастики."),
    ]
    books = [
        (1, "Евгений Онегин", 1833, 1),
        (2, "Капитанская дочка", 1836, 1),
        (3, "Заповедник", 1990, 2),
        (4, "Чемодан", 1987, 2),
        (5, "Преступление и наказание", 1866, 3),
        (6, "Идиот", 1869, 3),
        (7, "100 лет одиночества", 1967, 4),
        (8, "Осень патриарха", 1975, 4),
        (9, "Мастер и Маргарита", 1967, 5),
        (10, "Собачье сердце", 1925, 5),
        (11, "Сияние", 1977, 6),
        (12, "Оно", 1986, 6),
    ]
    cur.executemany(
        "INSERT OR IGNORE INTO Authors VALUES (?, ?, ?, ?, ?, ?);", authors)
    cur.executemany(
        "INSERT OR IGNORE INTO Books VALUES (?, ?, ?, ?);", books)
    con.commit()



# Задание 2. Вывод данных на экран

def show_books():
    print("\nТаблица Books:")
    print("(id, Title, Published_Date, Author_id)")
    for row in cur.execute("SELECT * FROM Books;"):
        print(row)


def show_authors():
    print("\nТаблица Authors:")
    print("(id, First_Name, Last_Name, Birth_Year, Death_Year, Bio)")
    for row in cur.execute("SELECT * FROM Authors;"):
        print(row)



# Задание 3. Добавление данных

def add_book():
    try: #чтобы программа не лагала при неверном вводе
        book_id = int(input("Введите id книги: "))
        title = input("Введите название книги: ")
        published_date = int(input("Введите год публикации: "))
        author_id = int(input("Введите id автора: "))
        cur.execute(
            "INSERT INTO Books VALUES (?, ?, ?, ?);",
            (book_id, title, published_date, author_id))
        con.commit()
        print("Книга добавлена!")
    except ValueError:
        print("Ошибка: id и год должны быть целыми числами.") #здесь прописан код на случай ошибки (если случайно вместо цифр вписали текст )
    except sqlite3.IntegrityError as e:
        print(f"Ошибка базы данных: {e}")


def add_author():
    try:
        author_id = int(input("Введите id автора: "))
        first_name = input("Введите имя: ")
        last_name = input("Введите фамилию: ")
        birth_year = int(input("Введите год рождения: "))
        death_raw = input("Введите год смерти (Enter, если жив): ").strip()
        death_year = int(death_raw) if death_raw else None
        bio = input("Введите краткую биографию: ").strip() or None
        cur.execute(
            "INSERT INTO Authors VALUES (?, ?, ?, ?, ?, ?);",
            (author_id, first_name, last_name, birth_year, death_year, bio))
        con.commit()
        print("Автор добавлен!")
    except ValueError:
        print("Ошибка: id и годы должны быть целыми числами.") #тоже на случай ошибки
    except sqlite3.IntegrityError as e:
        print(f"Ошибка базы данных: {e}")



# Задание 4. Меню программы

def main(): #делаем саму таблицу и наполняем её данными
    create_tables()
    fill_tables()

    print("Меню программы:")
    print("1) Отобразить данные об авторах;")
    print("2) Отобразить данные о книгах;")
    print("3) Добавить нового автора;")
    print("4) Добавить новую книгу;")
    print()
    choice = input("Введите соответствующее число (1-4): ").strip()

    if choice == "1": #чтобы отзывались нужные авторы из изначальных данных
        show_authors()
    elif choice == "2":
        show_books()
    elif choice == "3":
        add_author()
    elif choice == "4":
        add_book()
    else:
        print("Введено неверное значение")

    con.close() #закрываем соеднение с базой данных после того, как всё закончили


if __name__ == "__main__":
    main()
