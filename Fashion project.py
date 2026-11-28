import mysql.connector as mc
con=mc.connect(host="localhost", user="root", password="Home@1510")
cur=con.cursor()
#sql1="Create database Fashion"
#cur.execute(sql1)
sql2="Use Fashion"
cur.execute(sql2)
#sql3="Create table Products(Product_id varchar(10) primary key,Name varchar(50),\n
#Brand varchar(50),Size int(5),Price int(5),Qty int(10))"
#cur.execute(sql3)
con.commit()

def add():
    i=input("Enter PRODUCT ID:")
    n=input("Enter NAME of the product:")
    b=input("Enter the name of the BRAND:")
    s=int(input("Enter the SIZE of the product:"))
    p=int(input("Enter the PRICE of the product:"))
    q=int(input("Enter the QUANTITY of the product:"))
    data=(i,n,b,s,p,q)
    sql="Insert into Products values(%s,%s,%s,%s,%s,%s)"
    cur=con.cursor()
    cur.execute(sql,data)
    con.commit()
    print("DATA ENTERED SUCCESSFULLY.....")
    main()

def display():
    s="Select * from Products"
    cur=con.cursor()
    cur.execute(s)
    d=cur.fetchall()
    for k in d:
        print(k)
    main()
    
def search():
    print("Choose option for searching:")
    print("1. Product ID")
    print("2. Name")
    print("3. Brand")
    n=int(input("Press your choice:"))
    if n==1:
        pn=input("Enter Product ID:")
        sql4="Select * from Products where Product_id='{}'".format(pn)
        cur=con.cursor()
        cur.execute(sql4)
        d=cur.fetchall()
        for k in d:
            print(k)
        main()
    elif n==2:
          nm=input("Enter Name of the Product:")
          sql4="Select * from Products where Name='{}'".format(nm)
          cur=con.cursor()
          cur.execute(sql4)
          d=cur.fetchall()
          for k in d:
              print(k)
          main()
    elif n==3:
          br=input("Enter the Brand of the Product:")
          sql4="Select * from Products where Brand='{}'".format(br)
          cur=con.cursor()
          cur.execute(sql4)
          d=cur.fetchall()
          for k in d:
              print(k)
          main()
              
def sort():
    print("Choose option for sorting:")
    print("Product_id")
    print("Name")
    print("Brand")
    r=input("Press your Choice:")
    sql5="Select * from Products order by {}".format(r)
    cur=con.cursor()
    cur.execute(sql5)
    d=cur.fetchall()
    for l in d:
        print(l)
    main()
        
def update_id():
    D=input("Enter the Product_Name whose Product_id is to be updated:")
    E=input("Enter the new Product_id:")
    F="Update products set Product_id='{}' where Name='{}'".format(E,D)
    cur.execute(F)
    con.commit()
    if cur.rowcount>0:
        print("DATA UPDATED SUCCESSFULLY..........")
    else:
        print("NO DATA FOUND..........")
        
def update_name():
    G=input("Enter the Product_id whose Product_Name is to be updated:")
    H=input("Enter the new Product_Name:")
    cur.execute("Update products set Name='{}' where Product_id='{}'".format(H,G))
    if cur.rowcount>0:
        print("DATA UPDATED SUCCESSFULLY..........")
    else:
        print("NO DATA FOUND..........")
        
def update_brand():
    I=input("Enter the Product_id whose Brand is to be updated:")
    J=input("Enter the new Brand:")
    cur.execute("Update products set Brand='{}' where Product_id='{}'".format(J,I))
    if cur.rowcount>0:
        print("DATA UPDATED SUCCESSFULLY...........")
    else:
        print("NO DATA FOUND...........")
        
def update_size():
    K=input("Enter the Product_id whose Size is to be updated:")
    L=int(input("Enter the new Size:"))
    cur.execute("Update products set Size={} where Product_id='{}'".format(L,K))
    if cur.rowcount>0:
        print("DATA UPDATED SUCCESSFULLY............")
    else:
        print("NO DATA FOUND............")
        
def update_price():
    M=input("Enter the Product_id whose Price is to be updated:")
    N=int(input("Enter the new Price:"))
    cur.execute("Update products set Price={} where Product_id='{}'".format(N,M))
    if cur.rowcount>0:
        print("DATA UPDATED SUCCESSFULLY...........")
    else:
        print("NO DATA FOUND............")
        
def update_qty():
    O=input("Enter the Product_id whose Qty is to be updated:")
    P=int(input("Enter the new qty:"))
    cur.execute("Update products set Qty={} where Product_id='{}'".format(P,O))
    if cur.rowcount>0:
        print("DATA UPDATED SUCCESSFULLY...........")
    else:
        print("NO DATA FOUND............")

def update():
    print("Choose option for updation:")
    print("1. Product ID")
    print("2. Name")
    print("3. Brand")
    print("4. Size")
    print("5. Price")
    print("6. Quantity")
    R=int(input("Press the no. of your choice:"))
    if R==1:
        update_id()
    elif R==2:
        update_name()
    elif R==3:
        update_brand()
    elif R==4:
        update_size()
    elif R==5:
        update_price()
    elif R==6:
        update_qty()
    else:
        print("Wrong Choice")
    main()

def delete():
    print("Choose option for deletion:")
    print("1. Product ID")
    print("2. Name")
    print("3. Brand")
    ck=int(input("Enter your Choice no.:"))
    if ck==1:
           pd=input("Enter Product ID:")
           sql5="Delete from Products where Product_id='{}'".format(pd)
           cur=con.cursor()
           cur.execute(sql5)
           print("RECORD DELETED SUCCESSFULLY.....")
           main()
    elif ck==2:
           pn=input("Enter Name of the Product:")
           sql5="Delete from Products where Name='{}'".format(pn)
           cur=con.cursor()
           cur.execute(sql5)
           print("RECORD DELETED SUCCESSFULLY.....")
           main()
    elif ck==3:
           bd=input("Enter name of the Brand:")
           sql5="Delete from Products where Brand='{}'".format(bd)
           cur=con.cursor()
           cur.execute(sql5)
           print("RECORD DELETED SUCCESSFULLY.....")
           main()

def main():
    print("********************************************************************************")
    print("1. ADD NEW PRODUCT RECORD")
    print("2. DISPLAY ALL PRODUCT RECORDS")
    print("3. SEARCH PRODUCT RECORD")
    print("4. SORT PRODUCT RECORD")
    print("5. UPDATE PRODUCT RECORD")
    print("6. DELETE A PARTICULAR RECORD")
    print("7. QUIT")
    print("********************************************************************************")
    choice=input("Enter Task No.:")
    while True:
        if (choice=="1"):
            add()
        elif (choice=="2"):
            display()
        elif (choice=="3"):
            search()
        elif (choice=="4"):
            sort()
        elif (choice=="5"):
            update()
        elif (choice=="6"):
            delete()
        elif (choice=="7"):
            exit()
        else:
            print("Wrong choice.....")
main()
