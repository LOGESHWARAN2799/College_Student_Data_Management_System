import Student_Details_Management as sdm
import Details_Analysis as da
import Numaric_Analysis as na
import Statistical_Analysis as sa
import College_Data_Visualization as cdv



while True:
    print("\n",("="*50))
    print("\tCOLLEGE DATABASE MANAGEMENT SYSTEM\t")
    print(("="*50),"\n")

    print(  "1. Student Detail Management\n" \
            "2. Detail Analysis\n" \
            "3. Numaric Analysis\n" \
            "4. Statistical Analysis\n" \
            "5. Collge Data Visualization\n" \
            "6. Exit" )
    print(("="*50))
    menu=int(input("Choose The Menu Option: "))
   
    if menu>=1 and menu<=6:
        match menu:
            case 1:
                while True:
                    print("\n",("="*50))
                    print("\tSTUDENT DETAILS MANAGEMENT\t")
                    print(("="*50),"\n")
                    print(  "1. Add New Student Record\n" \
                            "2. Search Student Records\n"
                            "3. View All Student Records\n" \
                            "4. Update Student Records\n" \
                            "5. Delete Student Records\n" \
                            "6. Back To Dashboard" )
                    print(("="*50),"\n")
                    option=int(input("Choose The Option: "))
                    if option>=1 and option<=6:
                        match option:
                            case 1:
                                sdm.SD.Add_New_Student() 
                            case 2:
                                sdm.SD.Search_Student()
                            case 3:
                                sdm.SD.View_All_Student()
                            case 4:
                                sdm.SD.Update_Rrecords()
                            case 5:
                                sdm.SD.Delete_Records()
                            case 6:
                                break
                            

            case 2:
                print(("="*50))
            case 3:
                print(("="*50))
            case 4:
                print(("="*50))
            case 5:
                print(("="*50))
            case 6:
                print(("="*50))
                print("\nLOGOUT COMPLTETED !....\n")
                break

    else:
        print("Option Incorrect Choose Valid Menu Option!...")
        print(("="*50))



