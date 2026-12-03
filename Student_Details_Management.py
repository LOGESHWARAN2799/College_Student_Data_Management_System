import numpy as np
import pandas as pd


class Student_Details:

    def __init__(self):
        self.database=pd.read_csv("database/college_data.csv")

    def Add_New_Student(self):
        
        Student={"Roll_No":None,
                 "Name":None,
                 "Gender":None,
                 "Department":None,
                 "Year":None,
                 "Attendance":None,
                 "Maths":None,
                 "Physics":None,
                 "Core_Subject":None,
                 "Lab":None,
                 "Total_Marks":None,
                 "Average_Marks":None,
                 "Result":None}
        for head in Student:
            print("Enter",head," :")
            v=input()
            Student[head]=v

        print(Student)
        print("Enter The New Student Details Save 'Y' or Not 'N' ...")
        save=str(input("Enter: "))
        if save in 'yY':
            New_DF=pd.DataFrame([Student])
            self.database=pd.concat([self.database,New_DF],ignore_index=True)
            self.database.to_csv("database/college_data.csv",index=False)

            print("Saved")
        else:
            print("not Saved")

        print("Student added Seccess!")

    def View_All_Student(self):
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