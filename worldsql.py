import mysql.connector
import tkinter as tk
from tkinter import *


# Verbindingsparameters
host = "localhost"
user = "root"
password = "nagerballetjes"
database = "world"

# Verbinding maken
verbinding = mysql.connector.connect(
    host=host,
    user=user,
    password=password,
    database=database,
    port = 3307
)
cursor = verbinding.cursor()

#opstarten
venster = tk.Tk()
venster.title("Bowser")
venster.geometry("910x500")

landbox= tk.Listbox(venster,height=18,width=75,)

#afsluiten
cursor.close()
venster.mainloop()