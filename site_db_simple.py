import sqlite3
import pandas as pd

DB_NAME = 'app.db'

def get_connection():
    #соединение с бд
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

#  Абитуриенты 
def add_enrollee(name_enrollee):
    #добавить нового абитуриента
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('INSERT INTO enrollee (name_enrollee) VALUES (?)', (name_enrollee,))
    conn.commit()
    conn.close()

def delete_enrollee(enrollee_id):
    #удалить абитуриента по id
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('DELETE FROM enrollee WHERE enrollee_id = ?', (enrollee_id,))
    conn.commit()
    conn.close()

def get_all_enrollees():
    #получить список всех абитуриентов
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM enrollee')
    result = cursor.fetchall()
    conn.close()
    # Преобразуем Row объекты в словари
    return [dict(row) for row in result]

#  Предметы абитуриента 
def add_enrollee_subject(enrollee_id, subject_id, result):
    #добавить результат по предмету id для абитуриента id и пишем результат
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('INSERT INTO enrollee_subject (enrollee_id, subject_id, result) VALUES (?, ?, ?)', (enrollee_id, subject_id, result))
    conn.commit()
    conn.close()

def get_enrollee_subjects(enrollee_id):
    #получаем список предметов и баллов абитуриента по его id
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT subject_id, result FROM enrollee_subject WHERE enrollee_id = ?', (enrollee_id,))
    result = cursor.fetchall()
    conn.close()
    return [dict(row) for row in result]

#  Достижения абитуриента 
def add_enrollee_achievement(enrollee_id, achievement_id):
    #добавить id достижения абитуриенту по id
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('INSERT INTO enrollee_achievement (enrollee_id, achievement_id) VALUES (?, ?)', (enrollee_id, achievement_id))
    conn.commit()
    conn.close()

def get_enrollee_achievements(enrollee_id):
    #получить список достижений абитуриента по его id
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT achievement_id FROM enrollee_achievement WHERE enrollee_id = ?', (enrollee_id,))
    result = cursor.fetchall()
    conn.close()
    return [dict(row) for row in result]

#  Программы 
def add_program(name_program, department_id, plan):
    #добавить новую программу по ее названию, id департамена и плану набора
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('INSERT INTO program (name_program, department_id, plan) VALUES (?, ?, ?)', (name_program, department_id, plan))
    conn.commit()
    conn.close()

def get_all_programs():
    #получить список всех образовательных программ
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM program')
    result = cursor.fetchall()
    conn.close()
    return [dict(row) for row in result]

#  Предметы 
def get_all_subjects():
    #получить список всех предметов
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM subject')
    result = cursor.fetchall()
    conn.close()
    return [dict(row) for row in result]

#  Достижения 
def get_all_achievements():
    #получить список всех достижений
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM achievement')
    result = cursor.fetchall()
    conn.close()
    return [dict(row) for row in result]

#  Рейтинг (сумма баллов + бонусы) 
def get_enrollee_total_score(enrollee_id):
    #получить суммарный балл абитуриента по id с учетом бонусов
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT SUM(result) FROM enrollee_subject WHERE enrollee_id = ?', (enrollee_id,))
    score = cursor.fetchone()[0] or 0
    cursor.execute('''SELECT SUM(achievement.bonus) FROM enrollee_achievement JOIN achievement ON enrollee_achievement.achievement_id = achievement.achievement_id WHERE enrollee_achievement.enrollee_id = ?''', (enrollee_id,))
    bonus = cursor.fetchone()[0] or 0
    conn.close()
    return score + bonus

def get_rating():
    #получить рейтинг абитуриентов по убыванию
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('''
        SELECT 
            enrollee.enrollee_id, 
            enrollee.name_enrollee,
            SUM(enrollee_subject.result) + SUM(achievement.bonus) as total_score
        FROM enrollee
        LEFT JOIN enrollee_subject ON enrollee.enrollee_id = enrollee_subject.enrollee_id
        LEFT JOIN enrollee_achievement ON enrollee.enrollee_id = enrollee_achievement.enrollee_id
        LEFT JOIN achievement ON enrollee_achievement.achievement_id = achievement.achievement_id
        GROUP BY enrollee.enrollee_id, enrollee.name_enrollee
        ORDER BY total_score DESC
    ''')
    result = cursor.fetchall()
    conn.close()
    # Преобразуем результат через pandas
    df = pd.DataFrame(result, columns=['enrollee_id', 'name_enrollee', 'total_score'])
    return df.values.tolist()

def update_enrollee_name(enrollee_id, name_enrollee):
    # обновить фио абитуриента по id
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('UPDATE enrollee SET name_enrollee = ? WHERE enrollee_id = ?', (name_enrollee, enrollee_id))
    conn.commit()
    conn.close()

def update_enrollee_subject_score(enrollee_id, subject_id, new_result):
    #обновить балл id абитуриента по предмету по id и по новому баллу
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('UPDATE enrollee_subject SET result = ? WHERE enrollee_id = ? AND subject_id = ?', (new_result, enrollee_id, subject_id))
    conn.commit()
    conn.close()

print(get_rating())
#print(get_enrollee_total_score(1))
#print(get_all_subjects())

#update_enrollee_name(1, 'Зубенко Михаил Петрович')
#print(get_all_enrollees())

#update_enrollee_subject_score(1, 1, 100)
#print(get_enrollee_subjects(1))
