from tkinter import *
from tkinter import ttk
import json


class App:
  
  def __init__(self):
    self.window = Tk()
    self.title = self.window.title("Note Eleve")
    self.size  = self.window.geometry("920x480")
    self.bg = self.window["background"] = "#FFBBC7"

    self.students = self.charge_file()
    self.create_frame()
    self.create_widget()
    self.charger_student()

  def charge_file(self):
    with open("data.js", "r") as file:
      self.students = json.load(file)
      return self.students
  
  def write_file(self):
    with open("data.js", "w") as file:
      json.dump(self.students, file)

  
  def charger_student(self):
    for name, info in self.students.items():
      self.tree.insert("", END, text=name, values=(info["note"], info["appreciation"]))
  
  def add_student(self):
    self.students[self.name_input.get()] = {
      'note': self.note_input.get(),
      'appreciation': self.appr_input.get()
    }

    if self.note_input.get() == "" or self.appr_input.get() == "":
      self.note_input.delete(0, END)
      self.note_input.insert(0, "")
    else: 
      self.write_file()
      self.charger_student()

      
  # creation widget 
  def create_frame(self):
    self.framep = Frame(self.window, background="#FFBBC7")
    self.framep.pack(expand=True)

    self.frame1 = Frame(self.framep, background="#FFBBC7")
    self.frame1.grid(row=0, column=0, padx=30)

    self.frame2 = Frame(self.framep, background="#FFBBC7")
    self.frame2.grid(row=0, column=1, padx=30)

  def create_widget(self):
    self.nom = Label(self.frame1,text="name", bg="#FFBBC7", fg="white", font="Arial 10")
    self.nom.pack()

    self.name_input = Entry(self.frame1, bg="#AD6C16",  fg="White")
    self.name_input.pack()

    self.note = Label(self.frame1,text="note", bg="#FFBBC7", fg="white", font="Arial 10")
    self.note.pack()

    self.note_input = Entry(self.frame1, bg="#AD6C16",  fg="White")
    self.note_input.pack()

    self.appr = Label(self.frame1,text="ap)preciation", bg="#FFBBC7", fg="white", font="Arial 10")
    self.appr.pack()

    self.appr_input = Entry(self.frame1, bg="#AD6C16",  fg="White")
    self.appr_input.pack()

    self.button = Button(self.frame1, text="Add Student", bg="white", fg="#F59111", font="Arial 10", command=self.add_student)
    self.button.pack(pady=20)

    self.tree = ttk.Treeview(self.frame2, columns=("note", "appr"), show="tree headings")
    self.tree.heading("#0", text="name")
    self.tree.heading("note", text="note")
    self.tree.heading("appr", text="appr")
    
    self.tree.pack()

  def run(self):
    self.window.mainloop()


app = App()
app.run()


# def edit_student(name, note):
#   if name in students.keys():
#     students[name]["note"] = note
#     write_file(students)
#   else: 
#     print("le nom inscrit ne fait pas partie de la liste existante")

# def remove_student(name):
#   students = charge_file()
#   del students[name]


    
# def list_student():
#  for student in students:
#     print("nom:",student, ", note:",students[student]["note"])

# def student(name):
  
#   note_info = students.get(name)
  
#   if note_info:
#     print(f"nom: {name}, note: {note_info["note"]}")
#   else: 
#     print("le nom inscrit ne fait pas partie de la liste existante")




