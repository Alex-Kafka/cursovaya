import sqlite3

# Подключение к базе данных
conn = sqlite3.connect('app.db')
cursor = conn.cursor()

# Выполнение запроса для получения списка таблиц
cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")

# Извлечение всех результатов и вывод названий таблиц
tables = cursor.fetchall()
for table in tables:
    print(table[0])

# Закрытие соединения
conn.close()