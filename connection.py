import pymysql
con = pymysql.connect(host="localhost",
                    user = "root",
                    password = "Jenish")

cursor = con.cursor()   #save

cursor.execute("Create database if not exists Python_db_Parctice")

con.commit()

con = pymysql.connect(host="localhost",
                    user = "root",
                    password = "Jenish",
                    database = "Python_db_Parctice")

Cursor = con.cursor()
Cursor.execute("Create table if not exists Student(id int primary key auto_increment, name varchar(20), subject varchar(20),score int)")


if(con):
    print("Success")
else:
    print("Error..")

con.commit()    #save