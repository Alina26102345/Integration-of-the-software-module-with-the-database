import tkinter as tk
from tkinter import messagebox

from db.db_manager import DatabaseManager
from models.user import User


class App:
    def __init__(self, root):
        self.db = DatabaseManager("database/database.db")
        self.db.create_table()

        self.root = root
        self.root.title("Управление пользователями")
        self.root.geometry("420x520")
        self.root.resizable(False, False)
        self.root.configure(bg="#f4f6f8")

        self.FONT_MAIN = ("Segoe UI", 10)
        self.FONT_TITLE = ("Segoe UI", 14, "bold")

        # ===== Заголовок =====
        tk.Label(
            root,
            text="База данных пользователей",
            font=self.FONT_TITLE,
            bg="#f4f6f8"
        ).pack(pady=15)

        # ===== Форма =====
        form = tk.Frame(root, bg="#f4f6f8")
        form.pack(pady=10, padx=15, fill="x")

        self.name_entry = self._create_entry(form, "Имя")
        self.age_entry = self._create_entry(form, "Возраст / ID для удаления")
        self.email_entry = self._create_entry(form, "Email")

        # ===== Кнопки =====
        buttons = tk.Frame(root, bg="#f4f6f8")
        buttons.pack(pady=15)

        self._create_button(buttons, "➕ Добавить пользователя", self.add_user)
        self._create_button(buttons, "📋 Показать пользователей", self.show_users)
        self._create_button(buttons, "❌ Удалить пользователя", self.delete_user, "#dc2626")

        # ===== Поле вывода =====
        self.text = tk.Text(
            root,
            height=10,
            font=self.FONT_MAIN,
            relief="solid",
            bd=1
        )
        self.text.pack(padx=15, pady=15, fill="both")

    # ---------- ВСПОМОГАТЕЛЬНЫЕ МЕТОДЫ ----------
    def _create_entry(self, parent, label_text):
        frame = tk.Frame(parent, bg="#f4f6f8")
        frame.pack(pady=5, fill="x")

        tk.Label(
            frame,
            text=label_text,
            font=self.FONT_MAIN,
            bg="#f4f6f8"
        ).pack(anchor="w")

        entry = tk.Entry(frame, font=self.FONT_MAIN, relief="solid")
        entry.pack(fill="x")
        return entry

    def _create_button(self, parent, text, command, color="#2563eb"):
        tk.Button(
            parent,
            text=text,
            command=command,
            font=self.FONT_MAIN,
            bg=color,
            fg="white",
            activebackground="#1e40af",
            activeforeground="white",
            relief="flat",
            padx=10,
            pady=6,
            width=30
        ).pack(pady=5)

    # ---------- ЛОГИКА ----------
    def add_user(self):
        name = self.name_entry.get()
        age = self.age_entry.get()
        email = self.email_entry.get()

        if not name or not age or not email:
            messagebox.showerror("Ошибка", "Заполните все поля")
            return

        if not age.isdigit():
            messagebox.showerror("Ошибка", "Возраст должен быть числом")
            return

        user = User(name, int(age), email)
        self.db.add_user(user.name, user.age, user.email)

        messagebox.showinfo("Готово", "Пользователь добавлен")
        self.clear_fields()

    def show_users(self):
        self.text.delete(1.0, tk.END)
        users = self.db.get_users()

        if not users:
            self.text.insert(tk.END, "База данных пуста\n")
            return

        for u in users:
            self.text.insert(
                tk.END,
                f"ID: {u[0]} | {u[1]} | {u[2]} лет | {u[3]}\n"
            )

    def delete_user(self):
        user_id = self.age_entry.get()

        if not user_id.isdigit():
            messagebox.showerror("Ошибка", "Введите ID пользователя")
            return

        self.db.delete_user(int(user_id))
        messagebox.showinfo("Готово", "Пользователь удалён")
        self.clear_fields()

    def clear_fields(self):
        self.name_entry.delete(0, tk.END)
        self.age_entry.delete(0, tk.END)
        self.email_entry.delete(0, tk.END)
