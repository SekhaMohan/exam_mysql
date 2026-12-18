import mysql.connector
class Employee_management:
    def __init__(self):
        try:
            self.con = mysql.connector.connect(user="root", password="root", host="localhost",
                                               database="Employee_management")
            print(self.con)
        except:
            print("connection failed")
    def Insert(self,employee_id,name,age,department,salary):
        try:
            cursor=self.con.cursor()
            query="insert into employees(employee_id,name,age,department,salary) values(%s,%s,%s,%s,%s)"
            data=(employee_id,name,age,department,salary)
            cursor.execute(query, data)
            self.con.commit()
            print("Data inserted successfully")
        except:
            print("Failed to insert")
    def Display(self):
        try:
            cursor=self.con.cursor()
            query="select * from employees"
            cursor.execute(query)
            records=cursor.fetchall()
            if records:
                for row in records:
                    print(row)
            else:
                print("record not found")
        except:
            print("Failed to Display")
    def Search(self,employee_id):
        try:
            cursor=self.con.cursor()
            query="select * from employees where employee_id=%s"
            data=(employee_id,)
            cursor.execute(query,data)
            record=cursor.fetchone()
            if record:
                print(record)
            else:
                 print("record not found")
        except:
            print("Search failed")
    def Update(self,employee_id,salary):
        try:
            cursor=self.con.cursor()
            query="update employees set salary=%s where employee_id=%s"
            data=(salary,employee_id)
            cursor.execute(query,data)
            self.con.commit()
            if cursor.rowcount>0:
                print("Updated successfully")
            else:
                print("No record found")
        except:
            print("Failed to update")
    def Delete(self,employee_id):
        try:
            cursor=self.con.cursor()
            query="delete from employees where employee_id=%s"
            data=(employee_id, )
            cursor.execute(query,data)
            self.con.commit()
            if cursor.rowcount>0:
                print("data deleted successfully")
            else:
                print("no record found")
        except:
            print("failed to delete the data")
    def Retrieve(self):
        try:
            cursor=self.con.cursor()
            query="select * from employees where salary>50000"
            cursor.execute(query)
            records = cursor.fetchall()
            if records:
                for row in records:
                    print(row)
            else:
                print("record not found")
        except:
            print("Failed to Display")
    def Count(self):
        try:
            cursor = self.con.cursor()
            query = "select department,count(*) from employees group by department"
            cursor.execute(query)
            records = cursor.fetchall()
            if records:
                for row in records:
                    print(row)
            else:
                print("record not found")
        except:
            print("Failed to count employees")
    def View(self):
        try:
            cursor = self.con.cursor()
            query = "select * from employees where salary=(select distinct salary from employees order by salary desc limit 1 offset 1)"
            cursor.execute(query)
            records = cursor.fetchall()
            if records:
                for row in records:
                    print(row)
            else:
                print("Second highest salary does not exist")
        except:
            print("Failed to retrieve employee details")
e=Employee_management()

while(1):
    print("MENU DRIVEN")
    print("1.INSERT")
    print("2.DISPLAY")
    print("3.SEARCH")
    print("4.UPDATE")
    print("5.DELETE")
    print("6.RETRIEVE")
    print("7.COUNT")
    print("8.VIEW")

    ch=int(input("Enter the choice:"))

    if ch==1:
        i=int(input("Enter the employee_id:"))
        n=input("Enter the name:")
        a=int(input("Enter the age:"))
        d=input("Enter the department:")
        s=int(input("Enter the salary:"))
        e.Insert(i,n,a,d,s)
    elif ch==2:
        e.Display()
    elif ch==3:
        i = int(input("Enter the employee_id:"))
        e.Search(i)
    elif ch==4:
        i = int(input("Enter the employee_id:"))
        s = int(input("Enter the new salary:"))
        e.Update(i,s)
    elif ch==5:
        i = int(input("Enter the employee_id:"))
        e.Delete(i)
    elif ch==6:
        e.Retrieve()
    elif ch==7:
        e.Count()
    elif ch==8:
        e.View()
    else:
        exit()