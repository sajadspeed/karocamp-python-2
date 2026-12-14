from models import Student

student = Student()

student.all()
student.filter()

student[0:2]


student.log_query()

for std in student:
    pass
