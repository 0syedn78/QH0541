from cProfile import label
from tkinter import *
from tkinter import messagebox
from functools import partial
import sqlite3
from tkinter.ttk import LabeledScale
import xml.etree.ElementTree as ET
from datetime import datetime
from xml.dom import minidom
#windoe using tk

tkWindow = Tk()
tkWindow.geometry("400x200")
tkWindow.title("Login to the app")

def export_to_xml():
    db= sqlite3.connect("C:\\Users\\Admin\\Downloads\\db1.db")
    cursor = db.cursor()
    cursor.execute("Select * From Login_Details")
    rows = cursor.fetchall()
    db.close()

    root = ET.Element("Users")
    root.set("Created", datetime.now().isoformat())

    for username, password in rows:
        user_elem = ET.SubElement(root, "user")
        user_elem.set("username", username)
        user_elem.set("password", password)


    xml_str = minidom.parseString(ET.tostring(root)).toprettyxml(indent=" ")
    with open("login_details.xml", "w", encoding = "utf-8") as file:
        file.write(xml_str)

export_to_xml()


def hashing(password):
    return hashlib



def validateLogin():
    db = sqlite3.connect("C:\\Users\\Admin\\Downloads\\db1.db")
    cursor = db.cursor()
    value_username = username.get()
    value_password = password.get()
    sql_query = "Select * FROM Login_details WHERE User_Login= '"+ value_username + "'AND User_password= '" + value_password + "';"
    cursor.execute(sql_query)
    output1 = cursor.fetchone()
    if(output1):
        print(" Login Successful")
        messagebox.showinfo("showinfo", "Correct username and password")
    else:
        print("Invalid details")
        messagebox.showwarning("Warning", "Incorrect details")

    print(output1)
    db.close()

def register_new():
    db = sqlite3.connect("C:\\Users\\Admin\\Downloads\\db1.db")
    cursor = db.cursor()
    value_username = username.get()
    value_password = password.get()
    sql_query = "Select User_Login FROM login_details WHERE User_Login= '" + value_username + "';"
    cursor.execute(sql_query)
    user = cursor.fetchone()
    if(user):
        messagebox.showwarning("warning", f"Username {user} already exists!")
    else:
        sql_insert = "INSERT INTO login_details VALUES (?, ?)"
        cursor.execute(sql_insert, value_username, value_password)
        messagebox.showinfo("Registration successful")
        db.commit()
    db.close()

#username
userLabel = Label(tkWindow, text="username").grid(row=0, column=0)
username = StringVar()
userEntry = Entry(tkWindow, textvariable=username).grid(row=0, column=1)

#password
passLabel = Label(tkWindow, text="password").grid(row=1, column=0)
password = StringVar()
passEntry = Entry(tkWindow, textvariable=password).grid(row=1, column=1)


#login box
LoggingButton = Button(tkWindow, text="Login", command=validateLogin).grid(row=2, column=0)

# register button - trigger the reg
registerButton = Button(tkWindow, text="Register", command=register_new).grid(row=3, column= 1)

tkWindow, mainloop()