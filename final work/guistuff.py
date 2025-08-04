from sqlite3.dbapi2 import SQLITE_SELECT, Row
from tkinter import *
import sqlite3
from tkinter import messagebox
from tkinter import ttk
import random


conn = sqlite3.connect('accomodationDatabase.db')
cursor = conn.cursor()

class user:
    def __init__(self, userID="ID", Name='X',email = "dadad", password='Bristol'):
        self.__userID = userID #private variable
        self.__Name = Name #private variable
        self.__email = email #private variable
        self.__password = password
    def setuserID(self, userID):
        self.__userID = userID
    def setName(self, Name):
        self.__Name = Name
    def setemail(self,email):
        self.__email = email
    def setpassword(self,password):
        self.__password = password
    def getuserID(self):
        return self.__userID
    def getName(self):
        return self.__Name
    def getemail(self):
        return self.__email
    def getpassword(self):
        return self.__password
    def studentWindow():
    # Toplevel object which will
    # be treated as a new window
    
        newWindow = Toplevel(l)
        
        applyAccomm = ttk.Notebook(newWindow)
        applyAccomm.pack(pady=15)

        frame2 = Frame(applyAccomm, width = 500, height = 500,)
        frame2.pack(fill="both", expand=2)
        applyAccomm.add(frame2, text="apply accommodation")

        apply = Button(frame2,text="apply for accommodation", command= lambda: [application.studentApply(frame2, newWindow), apply.destroy()])
        apply.grid(row=1, column=1) 



        
        
    
        # sets the title of the
        # Toplevel widget
        newWindow.title("New Window")
    
        # sets the geometry of toplevel
        newWindow.geometry("1000x550")
    
        # A Label widget to show in toplevel
        Label(newWindow,
            text ="This is the student window").pack()

class warden:
    def __init__(self, wardenID = ''):
        self.__wardenID = wardenID
    def setwardenID(self,wardenID):
        self.__wardenID = wardenID
    def getwardenID(self):
        return self.__wardenID
    def func(value):
        cs_entry = value
        return cs_entry
    def wardenwindow():
        # Toplevel object which will
        # be treated as a new window

        
        newWindowW = Toplevel(l)

        mainTab = ttk.Notebook(newWindowW)
        mainTab.pack(pady=15)

        partialeditroomdetails = Frame(mainTab, width = 600, height = 600,)
        partialeditroomdetails.pack(fill="both", expand=2)

        mainTab.add(partialeditroomdetails, text="Edit Room Details")

        style = ttk.Style()

        # Pick A Theme
        style.theme_use('default')

        # Configure the Treeview Colors
        style.configure("Treeview",
            background="lightblue",
            foreground="black",
            rowheight=25,
            fieldbackground="#D3D3D3",)

        tree_frame = Frame(partialeditroomdetails)
        tree_frame.pack(pady=10)

        tree_scroll = Scrollbar(tree_frame)
        tree_scroll.pack(side=RIGHT, fill=Y)

        

        tree = ttk.Treeview(tree_frame, yscrollcommand=tree_scroll.set, selectmode= "extended")
        tree.pack()
        tree['columns'] = ("leasenumber", "hallname", "hallnumber","roomnumber", "studentname", "occupancy", "cleaningstatus")

        tree.column("#0", width=0, stretch=NO)
        tree.column("leasenumber", anchor=W, width=100)
        tree.column("hallname", anchor=W, width=100)
        tree.column("hallnumber", anchor=CENTER, width=140)
        tree.column("roomnumber", anchor=CENTER, width=140)
        tree.column("studentname", anchor=CENTER, width=140)
        tree.column("occupancy", anchor=CENTER, width=140)
        tree.column("cleaningstatus", anchor=CENTER, width=140)

        tree.heading("#0",text='', anchor=W)
        tree.heading("leasenumber",anchor=W,text="Lease Number")
        tree.heading("hallname",anchor=W,text="Hall Name")
        tree.heading("hallnumber",anchor=CENTER,text="Hall Number")
        tree.heading("roomnumber",anchor=CENTER,text="Room Number")
        tree.heading("studentname",anchor=CENTER,text="Student Name")
        tree.heading("occupancy",anchor=CENTER,text="Occupancy")
        tree.heading("cleaningstatus",anchor=CENTER,text="Cleaning Status")

        data_frame = LabelFrame(partialeditroomdetails, text="Record")
        data_frame.pack(fill="x", expand="yes", padx=20)

        choices = ['clean','dirty']
        dpd = StringVar()
        dpd.set('select')

        ln_label = Label(data_frame)
        ln_label.grid(row=0, column=0, padx=10, pady=10)
        ln_entry = Entry(data_frame)

        hn_label = Label(data_frame)
        hn_label.grid(row=0, column=2, padx=10, pady=10)
        hn_entry = Entry(data_frame)

        hnu_label = Label(data_frame)
        hnu_label.grid(row=0, column=4, padx=10, pady=10)
        hnu_entry = Entry(data_frame)

        rn_label = Label(data_frame)
        rn_label.grid(row=1, column=0, padx=10, pady=10)
        rn_entry = Entry(data_frame)

        sn_label = Label(data_frame)
        sn_label.grid(row=1, column=2, padx=10, pady=10)
        sn_entry = Entry(data_frame)

        oc_label = Label(data_frame)
        oc_label.grid(row=1, column=4, padx=10, pady=10)
        oc_entry = Entry(data_frame)

        cs_label = Label(data_frame, text="Cleaning Status")
        cs_label.grid(row=0, column=0, padx=10, pady=10)
        #cs_entry = Entry(data_frame)
        cs_entry = OptionMenu(data_frame,dpd,*choices)
        cs_entry.grid(row=0, column=1, padx=10, pady=10)

        id_label = Label(data_frame)
        id_label.grid(row=0, column=6, padx=10, pady=10)
        id_entry = Entry(data_frame)


        def query_database():
    # Clear the Treeview
            for record in tree.get_children():
                tree.delete(record)

            cursor.execute("SELECT rowid, * FROM mangview")
            records = cursor.fetchall()
            
            # Add our data to the screen
            global count
            count = 0
            
            #for record in records:
            #	print(record)


            for record in records:
                tree.insert(parent='', index='end', iid=count, text='', values=(record[1], record[2], record[3], record[4], record[5], record[6],record[7]))
                count +=1
            # Commit changes
            conn.commit()
            # Select Record
            
        def select_record(e):
            # Clear entry boxes
            ln_entry.delete(0, END)
            hn_entry.delete(0, END)
            hnu_entry.delete(0, END)
            rn_entry.delete(0, END)
            sn_entry.delete(0, END)
            oc_entry.delete(0, END)

            # Grab record Number
            selected = tree.focus()
            # Grab record values
            values = tree.item(selected, 'values')

            # outpus to entry boxes
            ln_entry.insert(0, values[0])
            hn_entry.insert(0, values[1])
            hnu_entry.insert(0, values[2])
            rn_entry.insert(0, values[3])
            sn_entry.insert(0, values[4])
            oc_entry.insert(0, values[5])

        # Update record
        def update_record():
            # Grab the record number
            selected = tree.focus()
            # Update record
            tree.item(selected, text="", values=(ln_entry.get(), hn_entry.get(), hnu_entry.get(), rn_entry.get(), sn_entry.get(), oc_entry.get(), dpd.get(),id_entry.get()))

            # Update the database
            # Create a database or connect to one that exists
            conn = sqlite3.connect('accomodationDatabase.db')

            # Create a cursor instance
            c = conn.cursor()

            c.execute("""UPDATE mangview SET
                leasenumber = :leasenumber,
                hallname = :hallname,
                hallnumber = :hallnumber,
                roomnumber = :roomnumber,
                studentname = :studentname,
                occupancy = :occupancy,
                cleaningstatus = :cleaningstatus

                WHERE oid = :oid""",
                {
                    'leasenumber': ln_entry.get(),
                    'hallname': hn_entry.get(),
                    'hallnumber': hnu_entry.get(),
                    'roomnumber': rn_entry.get(),
                    'studentname': sn_entry.get(),
                    'occupancy': oc_entry.get(),
                    'cleaningstatus': dpd.get(),
                    'oid': id_entry.get(),
                })
            


            # Commit changes
            conn.commit()

            # Close our connection
            conn.close()


            # Clear entry boxes
            ln_entry.delete(0, END)
            hn_entry.delete(0, END)
            hnu_entry.delete(0, END)
            rn_entry.delete(0, END)
            sn_entry.delete(0, END)
            oc_entry.delete(0, END)
            #cs_entry.delete(0, END)

        # add new record to database

        # Add Buttons
        button_frame = LabelFrame(partialeditroomdetails, text="Commands")
        button_frame.pack(fill="x", expand="yes", padx=20)

        update_button = Button(button_frame, text="Update Record", command=update_record)
        update_button.grid(row=0, column=0, padx=10, pady=10)

        # Bind the treeview
        tree.bind("<ButtonRelease-1>", select_record)
        query_database()    
    
    # sets the title of the
    # Toplevel widget
        newWindowW.title("Warden View")

        # sets the geometry of toplevel
        newWindowW.geometry("1000x550")

        # A Label widget to show in toplevel
        Label(newWindowW,
            text ="this is the warden window").pack()
  
class hallmanager:
    def __init__(self, hallmangID = ""):
        self.__hallmangID = hallmangID
    def sethallmangID(self,hallmangID):
        self.__hallmangID = hallmangID
    def gethallmangId(self):
        return self.__hallmangID
    def hallwindow():
        # Toplevel object which will
        # be treated as a new window

        
        newWindowH = Toplevel(l)



        tabmang = ttk.Notebook(newWindowH)
        tabmang.pack(pady=15)

        fulleditroomdetails = Frame(tabmang,width=500,height=500)
        fulleditroomdetails.pack(fill="both",expand=1)
        reviewapplication = Frame(tabmang, width = 500, height = 500)
        reviewapplication.pack(fill="both",expand=1)

        tabmang.add(reviewapplication, text="Review Application")
        tabmang.add(fulleditroomdetails, text="Edit Room Details")

        cursor.execute("""CREATE TABLE if not exists mangview (
        leasenumber text,
        hallname text,
        hallnumber integer,
        roomnumber text,
        studentname text,
        occupancy text,
        cleaningstatus text)
        """)
        def query_database():
        # Clear the Treeview
            for record in tree.get_children():
                tree.delete(record)

            cursor.execute("SELECT rowid, * FROM mangview")
            records = cursor.fetchall()
            
            # Add our data to the screen
            global count
            count = 0
            
            #for record in records:
            #	print(record)


            for record in records:
                tree.insert(parent='', index='end', iid=count, text='', values=(record[0],record[1], record[2], record[3], record[4], record[5], record[6],record[7]),)
                count +=1
            # Commit changes
            conn.commit()

            # Add Some Style
        style = ttk.Style()

        # Pick A Theme
        style.theme_use('default')

        # Configure the Treeview Colors
        style.configure("Treeview",
            background="#D3D3D3",
            foreground="black",
            rowheight=25,
            fieldbackground="#D3D3D3")

        tree_frame = Frame(fulleditroomdetails)
        tree_frame.pack(pady=10)

        tree_scroll = Scrollbar(tree_frame)
        tree_scroll.pack(side=RIGHT, fill=Y)

        tree = ttk.Treeview(tree_frame, yscrollcommand=tree_scroll.set, selectmode= "extended")
        tree.pack()
        tree['columns'] = ("applicantID","leasenumber", "hallname", "hallnumber","roomnumber", "studentname", "occupancy", "cleaningstatus")

        tree.column("#0", width=0, stretch=NO)
        tree.column("applicantID",anchor= W,width=100)
        tree.column("leasenumber", anchor=W, width=100)
        tree.column("hallname", anchor=W, width=100)
        tree.column("hallnumber", anchor=CENTER, width=140)
        tree.column("roomnumber", anchor=CENTER, width=140)
        tree.column("studentname", anchor=CENTER, width=140)
        tree.column("occupancy", anchor=CENTER, width=140)
        tree.column("cleaningstatus", anchor=CENTER, width=140)

        tree.heading("#0",text='', anchor=W)
        tree.heading("applicantID", anchor=W,text="Applicant ID")
        tree.heading("leasenumber",anchor=W,text="Lease Number")
        tree.heading("hallname",anchor=W,text="Hall Name")
        tree.heading("hallnumber",anchor=CENTER,text="Hall Number")
        tree.heading("roomnumber",anchor=CENTER,text="Room Number")
        tree.heading("studentname",anchor=CENTER,text="Student Name")
        tree.heading("occupancy",anchor=CENTER,text="Occupancy")
        tree.heading("cleaningstatus",anchor=CENTER,text="Cleaning Status")
        
        data_frame = LabelFrame(fulleditroomdetails, text="Record")
        data_frame.pack(fill="x", expand="yes", padx=20)

        ln_label = Label(data_frame, text="leasenumber")
        ln_label.grid(row=0, column=0, padx=10, pady=10)
        ln_entry = Entry(data_frame)
        ln_entry.grid(row=0, column=1, padx=10, pady=10)

        hn_label = Label(data_frame, text="hallname")
        hn_label.grid(row=0, column=2, padx=10, pady=10)
        hn_entry = Entry(data_frame)
        hn_entry.grid(row=0, column=3, padx=10, pady=10)

        hnu_label = Label(data_frame, text="hallnumber")
        hnu_label.grid(row=0, column=4, padx=10, pady=10)
        hnu_entry = Entry(data_frame)
        hnu_entry.grid(row=0, column=5, padx=10, pady=10)

        rn_label = Label(data_frame, text="roomnumber")
        rn_label.grid(row=1, column=0, padx=10, pady=10)
        rn_entry = Entry(data_frame)
        rn_entry.grid(row=1, column=1, padx=10, pady=10)

        sn_label = Label(data_frame, text="studentname")
        sn_label.grid(row=1, column=2, padx=10, pady=10)
        sn_entry = Entry(data_frame)
        sn_entry.grid(row=1, column=3, padx=10, pady=10)

        oc_label = Label(data_frame, text="occupancy")
        oc_label.grid(row=1, column=4, padx=10, pady=10)
        oc_entry = Entry(data_frame)
        oc_entry.grid(row=1, column=5, padx=10, pady=10)

        cs_label = Label(data_frame, text="cleaningstatus")
        cs_label.grid(row=1, column=6, padx=10, pady=10)
        cs_entry = Entry(data_frame)
        cs_entry.grid(row=1, column=7, padx=10, pady=10)

        id_label = Label(data_frame, text="applicantid")
        id_label.grid(row=0, column=6, padx=10, pady=10)
        id_entry = Entry(data_frame)
        id_entry.grid(row=0, column=7, padx=10, pady=10)

        def up():
            rows = tree.selection()
            for row in rows:
                tree.move(row, tree.parent(row), tree.index(row)-1)

        # Move Rown Down
        def down():
            rows = tree.selection()
            for row in reversed(rows):
                tree.move(row, tree.parent(row), tree.index(row)+1)

        # Remove one record
        def remove_one():
            x = tree.selection()[0]
            tree.delete(x)

            # Create a database or connect to one that exists
            conn = sqlite3.connect('accomodationDatabase.db')

            # Create a cursor instance
            c = conn.cursor()

            # Delete From Database
            c.execute("DELETE from mangview WHERE oid=" + id_entry.get())
            
            # Commit changes
            conn.commit()

            conn.close()

            # Clear The Entry Boxes
            clear_entries()

            # Add a little message box for fun
            messagebox.showinfo("Deleted!", "Your Record Has Been Deleted!")

        # Remove Many records
        def remove_many():
            # Add a little message box for fun
            response = messagebox.askyesno("WOAH!!!!", "This Will Delete EVERYTHING SELECTED From The Table\nAre You Sure?!")

            #Add logic for message box
            if response == 1:
                # Designate selections
                x = tree.selection()

                # Create List of ID's
                ids_to_delete = []
                
                # Add selections to ids_to_delete list
                for record in x:
                    ids_to_delete.append(tree.item(record, 'values')[0])

                # Delete From Treeview
                for record in x:
                    tree.delete(record)

                # Create a database or connect to one that exists
                conn = sqlite3.connect('accomodationDatabase.db')

                # Create a cursor instance
                c = conn.cursor()
                

                # Delete Everything From The Table
                c.executemany("DELETE FROM mangview WHERE oid = ?", [(a,) for a in ids_to_delete])

                # Reset List
                ids_to_delete = []


                # Commit changes
                conn.commit()

                conn.close()

                # Clear entry boxes if filled
                clear_entries()


        # Remove all records
        def remove_all():
            # Add a little message box for fun
            response = messagebox.askyesno("WOAH!!!!", "This Will Delete EVERYTHING From The Table\nAre You Sure?!")

            #Add logic for message box
            if response == 1:
                # Clear the Treeview
                for record in tree.get_children():
                    tree.delete(record)

                # Create a database or connect to one that exists
                conn = sqlite3.connect('accomodationDatabase.db')

                # Create a cursor instance
                c = conn.cursor()

                # Delete Everything From The Table
                c.execute("DROP TABLE mangview")
                    
                # Commit changes
                conn.commit()

                # Close our connection
                conn.close()

                # Clear entry boxes if filled
                clear_entries()

                # Recreate The Table
                create_table_again()

        # Clear entry boxes
        def clear_entries():
            # Clear entry boxes
            id_entry.delete(0,END)
            ln_entry.delete(0, END)
            hn_entry.delete(0, END)
            hnu_entry.delete(0, END)
            rn_entry.delete(0, END)
            sn_entry.delete(0, END)
            oc_entry.delete(0, END)
            cs_entry.delete(0, END)



        # Select Record
        def select_record(e):
            # Clear entry boxes
            id_entry.delete(0,END)
            ln_entry.delete(0, END)
            hn_entry.delete(0, END)
            hnu_entry.delete(0, END)
            rn_entry.delete(0, END)
            sn_entry.delete(0, END)
            oc_entry.delete(0, END)
            cs_entry.delete(0, END)


            # Grab record Number
            selected = tree.focus()
            # Grab record values
            values = tree.item(selected, 'values')

            # outpus to entry boxes
            id_entry.insert(0,values[0])
            ln_entry.insert(0, values[1])
            hn_entry.insert(0, values[2])
            hnu_entry.insert(0, values[3])
            rn_entry.insert(0, values[4])
            sn_entry.insert(0, values[5])
            oc_entry.insert(0, values[6])
            cs_entry.insert(0, values[7])

        # Update record
        def update_record():
            # Grab the record number
            selected = tree.focus()
            # Update record
            tree.item(selected, text="", values=(id_entry.get(),ln_entry.get(), hn_entry.get(), hnu_entry.get(), rn_entry.get(), sn_entry.get(), oc_entry.get(), cs_entry.get(),))

            # Update the database
            # Create a database or connect to one that exists
            conn = sqlite3.connect('accomodationDatabase.db')

            # Create a cursor instance
            c = conn.cursor()

            c.execute("""UPDATE mangview SET
                leasenumber = :leasenumber,
                hallname = :hallname,
                hallnumber = :hallnumber,
                roomnumber = :roomnumber,
                studentname = :studentname,
                occupancy = :occupancy,
                cleaningstatus = :cleaningstatus

                WHERE oid = :oid""",
                {
                    'oid': id_entry.get(),
                    'leasenumber': ln_entry.get(),
                    'hallname': hn_entry.get(),
                    'hallnumber': hnu_entry.get(),
                    'roomnumber': rn_entry.get(),
                    'studentname': sn_entry.get(),
                    'occupancy': oc_entry.get(),
                    'cleaningstatus': cs_entry.get(),

                })
            


            # Commit changes
            conn.commit()
            conn.close()

            # Clear entry boxes
            id_entry.delete(0,END)
            ln_entry.delete(0, END)
            hn_entry.delete(0, END)
            hnu_entry.delete(0, END)
            rn_entry.delete(0, END)
            sn_entry.delete(0, END)
            oc_entry.delete(0, END)
            cs_entry.delete(0, END)


        # add new record to database
        

        def add_record():
            # Update the database
            # Create a database or connect to one that exists
            conn = sqlite3.connect('accomodationDatabase.db')

            # Create a cursor instance
            c = conn.cursor()

            # Add New Record
            c.execute("INSERT INTO mangview VALUES (:leasenumber, :hallname, :hallnumber, :roomnumber, :studentname, :occupancy, :cleaningstatus)",
                {
                    'leasenumber': ln_entry.get(),
                    'hallname': hn_entry.get(),
                    'hallnumber': hnu_entry.get(),
                    'roomnumber': rn_entry.get(),
                    'studentname': sn_entry.get(),
                    'occupancy': oc_entry.get(),
                    'cleaningstatus': cs_entry.get(),
                })
            

            # Commit changes
            conn.commit()

            # Clear entry boxes
            id_entry.delete(0,END)
            ln_entry.delete(0, END)
            hn_entry.delete(0, END)
            hnu_entry.delete(0, END)
            rn_entry.delete(0, END)
            sn_entry.delete(0, END)
            oc_entry.delete(0, END)
            cs_entry.delete(0, END)


            # Clear The Treeview Table
            tree.delete(*tree.get_children())

            # Run to pull data from database on start
            query_database()

        def create_table_again():
            # Create a database or connect to one that exists
            conn = sqlite3.connect('accomodationDatabase.db')

            # Create a cursor instance
            c = conn.cursor()

            # Create Table
            c.execute("""CREATE TABLE if not exists mangview (
                leasenumber text,
                hallname text,
                hallnumber integer,
                roomnumber text,
                studentname text,
                occupancy text,
                cleaningstatus text)
                """)
            
            # Commit changes
            conn.commit()

            # Close our connection
            conn.close()
        # Add Buttons
        button_frame = LabelFrame(fulleditroomdetails, text="Commands")
        button_frame.pack(fill="x", expand="yes", padx=20)

        update_button = Button(button_frame, text="Update Record", command=update_record)
        update_button.grid(row=0, column=0, padx=10, pady=10)

        add_button = Button(button_frame, text="Add Record", command=add_record)
        add_button.grid(row=0, column=1, padx=10, pady=10)

        remove_all_button = Button(button_frame, text="Remove All Records", command=remove_all)
        remove_all_button.grid(row=0, column=2, padx=10, pady=10)

        remove_one_button = Button(button_frame, text="Remove One Selected", command=remove_one)
        remove_one_button.grid(row=0, column=3, padx=10, pady=10)

        remove_many_button = Button(button_frame, text="Remove Many Selected", command=remove_many)
        remove_many_button.grid(row=0, column=4, padx=10, pady=10)

        move_up_button = Button(button_frame, text="Move Up", command=up)
        move_up_button.grid(row=0, column=5, padx=10, pady=10)

        move_down_button = Button(button_frame, text="Move Down", command=down)
        move_down_button.grid(row=0, column=6, padx=10, pady=10)

        select_record_button = Button(button_frame, text="Clear Entry Boxes", command=clear_entries)
        select_record_button.grid(row=0, column=7, padx=10, pady=10)

        # Bind the treeview
        tree.bind("<ButtonRelease-1>", select_record)
        query_database()


        fullmangview = """SELECT * from mangview"""
        cursor.execute(fullmangview)
        database = cursor.fetchall()

        fullstudentview = """SELECT * from studentdb"""
        cursor.execute(fullstudentview)
        student = cursor.fetchall()
        e=Label(reviewapplication,width=10,text='Student Name',borderwidth=2, relief='ridge',anchor='w',bg='green')
        e.grid(row=0,column=0)
        e=Label(reviewapplication,width=10,text='Lease Number',borderwidth=2, relief='ridge',anchor='w',bg='green')
        e.grid(row=0,column=1)
        e=Label(reviewapplication,width=10,text='Student Id',borderwidth=2, relief='ridge',anchor='w',bg='green')
        e.grid(row=0,column=2)


        i= 1
        for row in student:
            for j in range(len(row)):
                e = Label(reviewapplication,text=row[j], width=10)
                e.grid(row = i, column=j)
            i +=1

        
        # sets the title of the
        # Toplevel widget
        newWindowH.title("New Window")
    
        # sets the geometry of toplevel
        newWindowH.geometry("1000x550")
    
        # A Label widget to show in toplevel
        Label(newWindowH, text ="This is the hall manager window").pack()
    
class adminlogin:
    def __init__(self, adminID = "dsadad",adminEmail = "",adminPassword = ""):
        self.__adminID = adminID
        self.__adminEmail = adminEmail
        self.__adminPassword = adminPassword
    def setadminid(self,adminID):
        self.__adminID = adminID
    def setadminemail(self,adminEmail):
        self.__adminEmail = adminEmail
    def setadminpassword(self,adminPassword):
        self.__adminPassword = adminPassword
    def getadminid(self):
        return self.__adminID
    def getadminemail(self):
        return self.__adminEmail
    def getadminpassword(self):
        return self.__adminPassword
    def validation(n,p,d):
        Name = n.get()
        Password = p.get()
        Id = d.get()
        # manager, boss, h12345
        # warden, cleaner, w12345
        # student, house, s12345
        sqlite_select_query = """SELECT * from login"""
        cursor.execute(sqlite_select_query)
        records = cursor.fetchall()
        for row in records:
            if (Name == row[0]): ##database name
                if (Password == row[1]):
                    if (Id == row[2]):
                        if ("h" in Id):
                            hallmanager.hallwindow()
                        elif ("w" in Id):
                            warden.wardenwindow()
                        elif ("s" in Id):
                            user.studentWindow()   
    def show():

        # oid is the primary key , if not stated it will still be created just not shown
        cursor.execute("SELECT *, oid FROM login")
        
        records = cursor.fetchall()

        # loop through records
        print_records = ''
        for record in records:
            print_records += str(record) + "\n"
        
        show_label = Label(l, text=print_records)
        show_label.grid(row=5, column=0, columnspan=2, pady=10, padx=10, ipadx=137)


        conn.commit() 

class application:
    def __init__(self,applicationID = ""):
        self.__applicationId = applicationID
    def setappID(self,applicationID):
        self.__applicationId = applicationID
    def getappID(self):
        return self.__applicationId
    def studentApply(frame2,newWindow):
        name = Label(frame2, text="Enter your Name: ")
        name.grid(row=0, column=0)
        n = StringVar()
        name = Entry(frame2,textvariable=n,width=20,borderwidth=5)
        name.grid(row=0, column=1)
        s = StringVar()
        studlabel = Label(frame2, text="Enter your Student Id: ")
        studlabel.grid(row=1, column=0)
        studentid = Entry(frame2,textvariable=s, width=20,borderwidth=5 )
        studentid.grid(row=1, column=1)

        confirm = Button(frame2, text="Confirm Details", command=lambda: [application.Confirm(name,studentid), newWindow.destroy(), messagebox.showinfo("congrats")])
        confirm.grid(row=2, column=0, columnspan=2)
    def Confirm(name,studentid):
        n = name.get()
        s = studentid.get()
        l = random.randint(1000,9999)
        cursor.execute("INSERT INTO studentdb (studentname, leasenumber, studentid) VALUES (:studentname, :leasenumber, :studentid)",{
            "studentname": n,
            "leasenumber": l,
            "studentid": s
        })
        conn.commit()
        
l = Tk()

l.title("Login Page")

n = StringVar()
name = Entry(l,textvariable=n, width=20, borderwidth=5)
name.grid(row=0,column=1)

name_label = Label(l, text="Name")
name_label.grid(row=0, column=0)

p = StringVar()
password = Entry(l,textvariable=p, width=20, borderwidth=5, show="*")
password.grid(row=1, column=1)

password_label = Label(l, text="Password")
password_label.grid(row=1, column=0)

d = StringVar()
id = Entry(l,textvariable=d, width=20, borderwidth=5)
id.grid(row=2, column=1)

id_label = Label(l, text="Id")
id_label.grid(row=2, column=0)

login = Button(l, text="Login", command = lambda: adminlogin.validation(n,p,d))
login.grid(row=3, column=1)

show_btn = Button(l, text="Show records", command=lambda: adminlogin.show())
show_btn.grid(row=4, column=0, columnspan=2, pady=10,padx=10, ipadx=137)

l.mainloop()
                                      
conn.close()

