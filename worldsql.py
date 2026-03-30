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


#tabel
landbox= tk.Listbox(venster,height=18,width=75,)
landbox.grid(row = 0, column = 0, pady = 6, columnspan = 3)

#inhoud tabel
#functie oefening twee
def populatie_countries():
    cursor = verbinding.cursor()
    cursor.execute("SELECT country.Name, country.Population FROM country")
    resultaten = cursor.fetchall()
    for resultaat in resultaten:
        landbox.insert(tk.END, str(resultaat))
#button populaties
landbutton = tk.Button(venster,text="functie",command=populatie_countries)
landbutton.grid(row = 1, column = 2, pady = 3)

#afsluiten
cursor.close()
venster.mainloop()