from connect import conn,cursor
def get_student():
    cursor.execute("SELECT * from Students")
    for row in cursor.fetchall():
        print(row)
def get_courses():
    cursor.execute("SELECT * from Courses")
    for row in cursor.fetchall():
            print(row)
def get_enrollment():
    cursor.execute("SELECT * from Enrollment")
    for row in cursor.fetchall():
        print(row)

    
        
        