from connect import conn, cursor

def delete_student(student_id):
    sql="DELETE from Student Where StudentID= %s"
    cursor.execute=(sql,(student_id))
    conn.commit()
    print('Deleted Succesfullyy')
def delete_course(course_id):
    sql="Delete from courses Where course ID=%s"
    cursor.execute=(sql,(course_id))
    conn.commit()
    print("Deleted course succesfully")
def delete_enrollment(enrollment_id):
    sql="Delete from Enrollment Where Enrollment Id=%s"
    cursor.execute=(sql,(enrollment_id))
    conn.commit()
    print("Enrollment Deleted Succesfully")
