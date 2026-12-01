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
        print(("="*50),"\n")
        Search_Id=input("Enter The Student Id: ")
        Search_Name=input("Enter The Student Name: ")
        find=self.database[(self.database["Roll_No"].astype(str)==Search_Id) 
                                &
                                (self.database["Name"].astype(str)==Search_Name)]

        if find.empty:
            print(("="*50),"\n")
            print("The Student Record Not Found !...")
        else:
            print(("="*50))
            print("The Student Details Founded !...")
            print(("="*50),"\n")
            Student_Data=find.to_string(index=False)
            print(Student_Data)

    def Update_Rrecords(self):
        print(("="*50),"\n")
        Search_Id=input("Enter The Student Id: ")
        Search_Name=input("Enter The Student Name: ")
        find=self.database[(self.database["Roll_No"].astype(str)==Search_Id)
                           &
                           (self.database["Name"].astype(str)==Search_Name)]
        if find.empty:
            print(("="*50),"\n")
            print("The Student Record Not Found !...")
        else:
            print(("="*50))
            print("The Student Details Founded !...")
            print(("="*50),"\n")
            Student_Data=find.to_string(index=False)
            print(Student_Data)
            

    def Delete_Records(self):
        pass

SD=Student_Details()