import sqlite3

conn = sqlite3.connect('kiosk.db')
cursor = conn.cursor()

cursor.execute('''CREATE TABLE IF NOT EXISTS Announcements 
               (id INTEGER PRIMARY KEY, title TEXT, content TEXT, date_posted TEXT)''')

cursor.execute('''CREATE TABLE IF NOT EXISTS Schedules 
               (id INTEGER PRIMARY KEY, department TEXT, year_of_study INTEGER, subject TEXT, time_slot TEXT, room TEXT)''')

cursor.execute('''CREATE TABLE IF NOT EXISTS Faculty_Directory 
               (id INTEGER PRIMARY KEY, name TEXT, department TEXT, office_room TEXT, email TEXT)''')

cursor.executemany('''INSERT INTO Announcements (title, content, date_posted) VALUES (?, ?, ?)''', [
    ('Exam Registration Deadline', 'Please register for your final exams before Friday at 16:00.', '2026-06-04'),
    ('Library Hours Extended', 'The central library will remain open 24/7 during the exam session.', '2026-06-03')
])

cursor.executemany('''INSERT INTO Schedules (department, year_of_study, subject, time_slot, room) VALUES (?, ?, ?, ?, ?)''', [
    ('Computer Science', 1, 'Introduction to Programming', 'Monday 09:00 - 11:00', 'Room 302'),
    ('Computer Science', 1, 'Mathematical Analysis', 'Tuesday 11:00 - 13:00', 'Room 105'),
    ('Cybernetics', 2, 'Database Management Systems', 'Wednesday 14:00 - 16:00', 'Lab 4')
])

cursor.executemany('''INSERT INTO Faculty_Directory (name, department, office_room, email) VALUES (?, ?, ?, ?)''', [
    ('Prof. John Smith', 'Computer Science', 'Office 412', 'j.smith@university.edu'),
    ('Dr. Maria Ion', 'Cybernetics', 'Office 204', 'm.ion@university.edu')
])

conn.commit()
conn.close()
print("DATABASE CREATED SUCCESSFULLY!")