import csv
import os

FILE = "students.csv"

class StudentManager:

    def __init__(self):
        if not os.path.exists(FILE):
            with open(FILE, "w", newline="") as file:
                writer = csv.writer(file)
                writer.writerow(["Name", "Age", "Department"])

    def add_student(self, name, age, department):
        with open(FILE, "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([name, age, department])
        print("Student Added Successfully")

    def view_students():
        with open(FILE, "r") as file:
            print(file.read())

    def search_student(self, name):
        with open(FILE, "r") as file:
            reader = csv.reader(file)
            found = False
            for row in reader:
                if row and row[0].lower() == name.lower():
                    print(row)
                    found = True
            if not found:
                print("Student Not Found")

    def update_student(self, name, age, department):
        rows = []

        with open(FILE, "r") as file:
            reader = csv.reader(file)
            for row in reader:
                if row and row[0].lower() == name.lower():
                    rows.append([name, age, department])
                else:
                    rows.append(row)

        with open(FILE, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerows(rows)

        print("Student Updated")

    def delete_student(self, name):

        rows=[]

        with open(FILE,"r") as file:
            reader=csv.reader(file)
            for row in reader:
                if row and row[0].lower()!=name.lower():
                    rows.append(row)

        with open(FILE,"w",newline="") as file:
            writer=csv.writer(file)
            writer.writerows(rows)

        print("Student Deleted")

    def view_students(self):
        with open(FILE, "r") as file:
            reader = csv.reader(file)
            for row in reader:
                print(row)