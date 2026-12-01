import numpy as np
import pandas as pd


class Student_Details:

    def __init__(self):
        self.database=pd.read_csv("database/college_data.csv")

    def Add_New_Student(self):
        print("Student added Seccess!")

    def View_All_Dtudent(self):
        print(self.database)

    def Search_Student(self):
        self.Search_Id=input("Enter The Student Id: ")
        self.Search_Name=input("Enter The Student Name: ")
        self.find=self.database[(self.database["Roll_No"].astype(str)==self.Search_Id) 
                                &
                                (self.database["Name"].astype(str)==self.Search_Name)]

        if self.find.empty:
            print("The Student Record Not Found !...")
        else:
            print(self.find)

    def Update_Rrecords(self):
        pass

    def Delete_Records(self):
        pass

SD=Student_Details()