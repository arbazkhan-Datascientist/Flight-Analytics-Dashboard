import mysql.connector # this library is like bridge between python and MySQL,in this we write query in python but query execute in mySQL.

# Connect to the database server
try:
    conn = mysql.connector.connect(host='127.0.0.1',user='root',password='',database='indigo') # this code connected the database and return the database connection object , we store this object a variable like 'conn',we specify the name of database because there have multiple DB , is liye ham bas indig database se connection stablished krna hai, agar DB specify nahi kya to DB_name.TABLE_name likh kr query likh sakte hai

    mycursor = conn.cursor() # cursor object is main object it is used to write queries,it is make combination of both first connection object like conn and cursor method isko call karne par cursor object milta hai jisse store karliya inside this variable 'mycursor'
    print('connection stablished')
except:
    print('connection error')

# Create Database  on DB server

# mycursor.execute("CREATE DATABASE indigo") # execute is method when we rite query using cursor object then this method always used it is work query excute in the DB
# conn.commit() # jab bhi ham koi change kareng DB me to hamesha commit statement ko likhte hai, this code we comment after run query because database created i do not want to create one more database.that is comment
# additional info commit always conn object ke through hota hai


# Create table
#airport-> airport_id | Code | name | city
#mycursor.execute("""
#CREATE TABLE airport(
 #   airport_id  INTEGER PRIMARY KEY,
  #  code VARCHAR(10) NOT NULL,
   # city VARCHAR(50) NOT NULL,
    #name VARCHAR(250) NOT NULL
                 
#    )
#""")
#conn.commit()  # agar koi change karte hai DB par ALways we commit

# bar-bar table column create na ho isliye ise comment kar diya gya hai


# insert data to the table
#mycursor.execute("""
#INSERT INTO airport VALUES
#(1,'DEL','New Delhi','IGIA'),
#(2,'CCU','Kolkata','NSCA'),
#(3,'BOM','Mumbai','CSMA')
#""")
#conn.commit()


# search/Retrive
mycursor.execute("SELECT * FROM airport WHERE airport_id > 1")
data = mycursor.fetchall()  # we retive data from DB using fetchall()/fetchone method and store a variable like 'data' then print(data)
print(data)

for i in data: # name from tuple output = NSCA,CSMA
    print(i[3])


# UPDATE
#mycursor.execute("""
#UPDATE airport
#SET name = 'Bpmbay'
#WHERE airport_id = 3
#""")
#conn.commit()

    
#Reupdate
mycursor.execute("""
UPDATE airport 
SET name = 'CSMA'
WHERE airport_id = 3
""")
conn.commit()


# reupdate
mycursor.execute("""
UPDATE airport SET city = 'Bombay'
WHERE airport_id = 3             
""")

mycursor.execute("SELECT * FROM airport")
data = mycursor.fetchall()
print(data)


# DELETE
mycursor.execute("DELETE FROM airport WHERE airport_id = 3")
conn.commit()

mycursor.execute("SELECT * FROM airport")
data = mycursor.fetchall()
print(data)