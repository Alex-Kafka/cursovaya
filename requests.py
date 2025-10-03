import sqlite3
import pandas as pd

conn = sqlite3.connect('app.db')

# Список всех таблиц
TABLES = [
    'department',
    'subject',
    'enrollee',
    'achievement',
    'program',
    'enrollee_achievement',
    'program_enrollee',
    'program_subject',
    'enrollee_subject'
]

for table in TABLES:
    print(f'\nТаблица: {table}')
    df = pd.read_sql_query(f'SELECT * FROM {table}', conn)
    print(df)

conn.close()