import sqlite3


class DatabaseManager:
    """
    Класс для работы с базой данных SQLite
    """

    def __init__(self, db_path):
        """
        Подключение к базе данных с обработкой ошибок
        """
        self.db_path = db_path
        self.connection = None
        self.cursor = None

        try:
            self.connection = sqlite3.connect(self.db_path)
            self.cursor = self.connection.cursor()
            print("Подключение к базе данных успешно")
        except sqlite3.Error as error:
            print("ОШИБКА ПОДКЛЮЧЕНИЯ К БАЗЕ ДАННЫХ")
            print("Описание ошибки:", error)

    def create_table(self):
        if self.cursor is None:
            print("Операция невозможна: нет подключения к БД")
            return

        query = """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age INTEGER NOT NULL,
            email TEXT UNIQUE NOT NULL
        );
        """
        self.cursor.execute(query)
        self.connection.commit()

    def add_user(self, name, age, email):
        if self.cursor is None:
            print("Добавление невозможно: нет подключения к БД")
            return

        try:
            query = "INSERT INTO users (name, age, email) VALUES (?, ?, ?)"
            self.cursor.execute(query, (name, age, email))
            self.connection.commit()
        except sqlite3.Error as error:
            print("Ошибка добавления:", error)

    def get_users(self):
        if self.cursor is None:
            print("Получение данных невозможно: нет подключения к БД")
            return []

        query = "SELECT * FROM users"
        self.cursor.execute(query)
        return self.cursor.fetchall()

    def delete_user(self, user_id):
        if self.cursor is None:
            print("Удаление невозможно: нет подключения к БД")
            return

        query = "DELETE FROM users WHERE id = ?"
        self.cursor.execute(query, (user_id,))
        self.connection.commit()

    def close(self):
        if self.connection:
            self.connection.close()

