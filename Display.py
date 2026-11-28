

import mysql.connector as mc
con=mc.connect(host="localhost",
               user="root",
               password="Home@1510",
               database="Fashion")



if con.is_connected():
    print("Connected")
def display():
    s="Select * from Products"
    cur=con.cursor()
    cur.execute(s)
    d=cur.fetchall()
    for k in d:
        print(k)
display()
def search():
    print("Choose option for searching:")
    print("1. Product ID")
    print("2. Name")
    print("3. Brand")
    m=0
    n=int(input("Press your choice:"))
    if n==1:
        u=input("Enter Product ID:")
        sql4="Select * from Products where Product_id='{}'".format(u)
        cur=con.cursor()
        cur.execute(sql4)
        d=cur.fetchall()
        for m in d:
            print(m)
        m=1
search()
