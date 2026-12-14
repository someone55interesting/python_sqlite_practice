import sqlite3

# --- Шаг 1: Подключение и создание таблиц ---
connection = sqlite3.connect('company.db')
connection.execute('PRAGMA foreign_keys = ON')
cursor = connection.cursor()

# Создаем таблицу Отделов
cursor.execute("""
CREATE TABLE IF NOT EXISTS Departments (
    department_id INTEGER PRIMARY KEY,
    department_name TEXT NOT NULL
);
""")

# Создаем таблицу Сотрудников
cursor.execute("""
CREATE TABLE IF NOT EXISTS Employees (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    salary INTEGER NOT NULL,
    department_id INTEGER,
    FOREIGN KEY (department_id) REFERENCES Departments(department_id)
);
""")
# Примечание: FOREIGN KEY - это более строгий способ связать таблицы.
# Он гарантирует, что в Employees.department_id не может быть значения,
# которого нет в Departments.department_id.

# --- Шаг 2: Заполнение данными (с проверкой на дубликаты) ---

# Заполняем отделы
cursor.execute("SELECT COUNT(*) FROM Departments")
if cursor.fetchone()[0] == 0:
    departments_data = [
        (10, 'Разработка'),
        (20, 'Аналитика'),
        (30, 'Маркетинг')
    ]
    cursor.executemany("INSERT INTO Departments VALUES (?, ?)", departments_data)
    print("Отделы добавлены.")

# Заполняем сотрудников
cursor.execute("SELECT COUNT(*) FROM Employees")
if cursor.fetchone()[0] == 0:
    employees_data = [
        (1, 'Иван Петров', 150000, 10),
        (2, 'Анна Сидорова', 120000, 10),
        (3, 'Сергей Иванов', 200000, 20),
        (4, 'Елена Смирнова', 220000, 20),
        (5, 'Олег Кузнецов', 90000, 30),
        (6, 'Мария Васильева', 160000, 10)
    ]
    cursor.executemany("INSERT INTO Employees VALUES (?, ?, ?, ?)", employees_data)
    print("Сотрудники добавлены.")

connection.commit()

# --- Шаг 3: Выполнение запросов ---

print("\n--- Запрос 1: Имена сотрудников и названия их отделов ---")
cursor.execute("""
    SELECT Employees.name, Departments.department_name
    FROM Employees
    JOIN Departments ON Employees.department_id = Departments.department_id;
""")
for row in cursor.fetchall():
    print(row)


print("\n--- Запрос 2: Сотрудники из 'Разработки' с зарплатой > 130000 ---")
cursor.execute("""
    SELECT Employees.name
    FROM Employees
    JOIN Departments ON Employees.department_id = Departments.department_id
    WHERE Departments.department_name = 'Разработка' AND Employees.salary > 130000;
""")
for row in cursor.fetchall():
    print(row)


print("\n--- Запрос 3: Сотрудники с ЗП > 100000, с двойной сортировкой ---")
cursor.execute("""
    SELECT Employees.name, Departments.department_name, Employees.salary
    FROM Employees
    JOIN Departments ON Employees.department_id = Departments.department_id
    WHERE Employees.salary > 100000
    ORDER BY Departments.department_name ASC, Employees.salary DESC;
""")
for row in cursor.fetchall():
    print(row)


# --- Завершение ---
connection.close()
