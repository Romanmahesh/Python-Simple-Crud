from connect import conn, cursor
def update_student_email(student_id,new_email):
    sql="UPDATE Students set Email =%s where StudentID=%s"
    values=(new_email,student_id)
    cursor.execute(sql,values)
    conn.commit()
    print("Updated Email......")

def update_course_fee(course_id,new_fee):
    sql="Update Courses Set Fee=%s where CourseiD=%s"
    values=(new_fee,course_id)
    cursor.execute(sql,values)
    conn.commit()
    print("Courese Updated....")