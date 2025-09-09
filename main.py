from create import add_course, add_student, enroll_student
from read import get_courses, get_student, get_enrollment
from delete import delete_course, delete_student, delete_enrollment
from update import update_course_fee, update_student_email
from connect import conn, cursor

try:


    # Read
    print("\n--- Students ---")
    get_student()
    print("\n--- Courses ---")
    get_courses()
    print("\n--- Enrollments ---")
    get_enrollment()

    # Update
    update_student_email(101, "john.doe@newmail.com")
    update_course_fee(201, 60000.00)

    # Delete
    delete_enrollment(301)
    delete_student(101)
    delete_course(201)
    
    
    # Insert new data
    add_student(809, "John Doe", "john111@example.com", 22)
    add_course(2010, "Data Science2", "62Months", 50000.00)
    enroll_student(3011, 1012, 2012, "2025-89-09")

except Exception as e:
    print("❌ An error occurred:", e)

finally:
    # Close connection safely
    if cursor:
        cursor.close()
    if conn:
        conn.close()
    print("✅ Database connection closed.")
