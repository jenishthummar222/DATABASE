import pymysql

pyConnection = pymysql.connect(host="localhost",
                    user = "root",
                    password = "Jenish",
                    database = "Python_db_Parctice")

Cursor = pyConnection.cursor()
def addStudent():
    name = input("Enter Student Name :- ")
    subject = input("Enter Student Subject :- ")
    score = int(input("Enter Score :- "))

    sql = "insert into Student(name,subject,score) values ('%s','%s',%s)"
    args = (name,subject,score)

    Cursor.execute(sql % args)
    pyConnection.commit()      #save

    print("Successfully record inserted !!")

def viewByName(name):
    sql = "Select * from Student where name='%s'"

    Cursor.execute(sql % name)

    print(Cursor.fetchone())

def viewAll():
    sql = "Select * from Student"
    Cursor.execute(sql)

    all_data = Cursor.fetchall()

    for i in all_data:
        print(f"id : {i[0]}")
        print(f"name : {i[1]}")
        print(f"subject : {i[2]}")
        print(f"score : {i[3]}")

def updateRecord():
    name = input("Enter id Which record you want to update.")
    new_name = input("Enter New name :- ")
    subject = input("Enter new subject:- ")
    score= int(input("Enter new Score :- "))

    query = "update student set name = '%s',subject = '%s',score = '%s' where name = '%s' "
    args = (new_name,subject,score,name)

    Cursor.execute(query % args)
    pyConnection.commit()

def deletedRecord():
    name = input("Enter name which record you eant to delet ")

    query = "Delete from student where name ='%s'"
    Cursor.execute(query % name)
    pyConnection.commit()

menu = """
        MENU
-------------------
1: add Student
2: view student
3: all view
4: update student
5: delete student


"""

status = True

while status:
    print(menu)

    choice = int(input("Enter Your Choice :"))
    if choice == 1:
        addStudent()
    elif choice == 2:

        viewByName(input("Enter A Name :- "))
    elif choice == 3:
        viewAll()
    elif choice ==4:
        updateRecord()
    elif choice == 5:
        deletedRecord()
    else:
        break