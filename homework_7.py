import sqlite3

def connect_db():
    return sqlite3.connect("library.db")


def create_table():
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS books (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        author TEXT,
        publication_year INTEGER,
        genre TEXT,
        number_of_pages INTEGER,
        number_of_copies INTEGER
    )
    """)

    connection.commit()
    connection.close()
    print("Таблица создана!")


def insert_books():
    connection = connect_db()
    cursor = connection.cursor()

    books = [
        ("Гарри Поттер", "Джоан Роулинг", 1997, "Фэнтези", 500, 7),
        ("1984", "Джордж Оруэлл", 1949, "Антиутопия", 328, 3),
        ("Война и мир", "Лев Толстой", 1869, "Роман", 1200, 2),
        ("Мастер и Маргарита", "Михаил Булгаков", 1966, "Роман", 470, 5),
        ("Убийство в Восточном экспрессе", "Агата Кристи", 1934, "Детектив", 256, 4),
        ("Алиса в Стране чудес", "Льюис Кэрролл", 1865, "Сказка", 150, 6),
        ("Шерлок Холмс", "Артур Конан Дойл", 1892, "Детектив", 300, 4),
        ("Маленький принц", "Антуан де Сент-Экзюпери", 1943, "Сказка", 100, 8),
        ("Преступление и наказание", "Ф.М. Достоевский", 1866, "Роман", 600, 3),
        ("Три товарища", "Эрих Мария Ремарк", 1937, "Роман", 350, 2)
    ]

    cursor.execute("""
    INSERT INTO books (name, author, publication_year, genre, number_of_pages, number_of_copies)
    VALUES (?, ?, ?, ?, ?, ?)
    """, books)

    connection.commit()
    connection.close()

    print("10 книг добавлены в таблицу!")


if __name__ == "__main__":
    create_table()
    insert_books()
