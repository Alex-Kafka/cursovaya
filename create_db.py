import sqlite3

conn = sqlite3.connect('app.db')
cursor = conn.cursor()

cursor.execute('''CREATE TABLE department(
               department_id INTEGER PRIMARY KEY AUTOINCREMENT,
               name_department CHAR(50) NOT NULL
               );
''')

cursor.execute('''CREATE TABLE subject(
               subject_id INTEGER PRIMARY KEY AUTOINCREMENT,
               name_subject CHAR(50) NOT NULL
               );
''')

cursor.execute('''CREATE TABLE enrollee(
               enrollee_id INTEGER PRIMARY KEY AUTOINCREMENT,
               name_enrollee CHAR(50) NOT NULL
               );
''')

cursor.execute('''CREATE TABLE achievement(
               achievement_id INTEGER PRIMARY KEY AUTOINCREMENT,
               name_achievement CHAR(50) NOT NULL,
               bonus INTEGER NOT NULL
               );
''')

cursor.execute('''CREATE TABLE program(
               program_id INTEGER PRIMARY KEY AUTOINCREMENT,
               name_program INTEGER NOT NULL,
               department_id INTEGER NOT NULL,
               plan INTEGER NOT NULL,
               FOREIGN KEY (department_id) REFERENCES department(department_id) ON DELETE CASCADE
               );
''')

cursor.execute('''CREATE TABLE enrollee_achievement(
               enrollee_achiev_id INTEGER PRIMARY KEY AUTOINCREMENT,
               enrollee_id INTEGER NOT NULL,
               achievement_id INTEGER,
               FOREIGN KEY (enrollee_id) REFERENCES enrollee(enrollee_id) ON DELETE CASCADE,
               FOREIGN KEY (achievement_id) REFERENCES achievement(achievement_id) ON DELETE CASCADE
               );
''')

cursor.execute('''CREATE TABLE program_enrollee(
               program_enrollee_id INTEGER PRIMARY KEY AUTOINCREMENT,
               program_id INTEGER NOT NULL,
               enrollee_id INTEGER NOT NULL,
               priority INTEGER NOT NULL,
               original BOOLEAN NOT NULL,
               FOREIGN KEY (program_id) REFERENCES program(program_id) ON DELETE CASCADE,
               FOREIGN KEY (enrollee_id) REFERENCES enrollee(enrollee_id) ON DELETE CASCADE
               );
''')

cursor.execute('''CREATE TABLE program_subject(
               program_subject_id INTEGER PRIMARY KEY AUTOINCREMENT,
               program_id INTEGER NOT NULL,
               subject_id INTEGER NOT NULL,
               min_result INTEGER NOT NULL,
               FOREIGN KEY (program_id) REFERENCES program(program_id) ON DELETE CASCADE,
               FOREIGN KEY (subject_id) REFERENCES subject(subject_id) ON DELETE CASCADE
               );
''')

cursor.execute('''CREATE TABLE enrollee_subject(
               enrollee_subject_id INTEGER PRIMARY KEY AUTOINCREMENT,
               enrollee_id INTEGER NOT NULL,
               subject_id INTEGER NOT NULL,
               result INTEGER NOT NULL,
               FOREIGN KEY (enrollee_id) REFERENCES enrollee(enrollee_id) ON DELETE CASCADE,
               FOREIGN KEY (subject_id) REFERENCES subject(subject_id) ON DELETE CASCADE
               );

''')

conn.commit()
conn.close()