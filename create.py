from connect import conn, cursor
#insert
def add_student(student_id,full_name,email,age):
    sql="INSERT into Students(StudentId,Fullname,Email,age) Values (%s,%s,%s,%s)"
    values=(student_id,full_name,email,age)
    cursor.execute(sql,values)
    conn.commit()
    print("Added succesfully") 
def add_course(course_id,name,duration,fee):
    sql="INSERT into Courses(CourseID,CourseName,Duration,Fee) VALUES (%s,%s,%s,%s)"
    values=(course_id,name,duration,fee)
    cursor.execute(sql,values)
    conn.commit()
    print("courses Added Succesfully")
def enroll_student(enrollid,student_id,course_id,date):
    sql="INSERT into Enrollment(EnrollmentID,Student_ID,Courses_ID,Enrollment_date) VALUES(%s,%s,%s,%s)"
    values=(enrollid,student_id,course_id,date)
    cursor.execute(sql,values)
    conn.commit()
    print("Enrollment succesfull")