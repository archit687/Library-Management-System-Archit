import random
import json
from pathlib import Path
import string
from datetime import date,timedelta,datetime

class Library_student:
    # Student Login & Register
    Stu_data = 'student.json'
    Stu_dummy_data = [] 

    try:
        if Path(Stu_data).exists():
            with open(Stu_data,'r') as file:
                Stu_dummy_data = json.loads(file.read())
            
            
        else:
            print("No Such File Existed")
    except Exception as err:
        print("An Error Occured (Please Contact Developer)")
    
    @staticmethod
    def student_id():
        num = random.choices(string.digits,k = 6)
        alpha = random.choices(string.ascii_letters,k = 2)
        special = random.choices("#@",k = 1)
        id = num + alpha + special

        return "".join(id)
    @staticmethod
    def Library_update():
        with open(Library_student.Stu_data,'w') as file:
            file.write(json.dumps(Library_student.Stu_dummy_data))
        
    @staticmethod
    def Validation(info):
        if len(info["Phone"]) != 10:
            print("Invalid Phone Number")
        hash = False
        c_hash = 0
        for i in info["Email"]:
            if i == '@':
                hash = True
                c_hash = 1
                return 1
                # break
        if c_hash == 0:
            print("Invalid Email (Please Follow the Register Process Again)")   
                
        


    def Login_Register_student(self):
        print("Press R/r For Registration")
        print("Press L/l for Login")

        check = input("Enter Your Response -> ")

        if(check == 'R' or check == 'r'):
            print("        Register        ")

            info = {
                "Student_Id":Library_student.student_id(),   # Continue From Here
                "Name":input("Enter Your Name -> "),
                "Age":int(input("Enter Your Age -> ")),
                "Course":input("Enter Your Course -> "),
                "Semester":int(input("Enter Your Semester(1,2,..) -> ")),
                "Phone":input("Enter Your Phone No -> "),
                "Email":input("Enter Your Email -> "),
                "Password":input("Create a Password -> ")
            }            

            # def Validation():
            #     if len(info["Phone"]) != 10:
            #         print("Invalid Phone Number")
            #     hash = False
            #     c_hash = 0
            #     for i in info["Email"]:
            #         if i == '@':
            #             hash = True
            #             c_hash = 1
            #             break
            #     if c_hash == 0:
            #         print("Invalid Email (Please Follow the Login/Register Process Again)")
            
            n = Library_student.Validation(info)

            if(n == 1):
                Library_student.Stu_dummy_data.append(info)
                Library_student.Library_update()
                print(f"Please Remember Your Student ID -> {info['Student_Id']}")
                print("Registration Successfull")
            
            # print(info)
        
        if(check == 'L' or check == 'l'):
            print("        Login        ")

            data = {
                "Student_id":input("Enter Your Student ID -> "),
                "Password":input("Enter Your Password -> ")
            }
            check = False
            num = 0
            for i in Library_student.Stu_dummy_data:
                if i['Student_Id'] == data['Student_id'] and i['Password'] == data["Password"]:
                    print("Login Successfull")
                    check = True
                    break
                num += 1
                # print(num)


            if check == True:
                print("Press 1 (Issue Book)")
                print("Press 2 (Return Book)")
                print("Press 3 (Student Management)")

                response = int(input("Your Response -> "))

                S1 = issue_Book()
                if(response == 1):
                    st_id = data["Student_id"]
                    S1.Book_issue(st_id)

                if(response == 2):
                    st_id = data["Student_id"]
                    S1.Return_Book(st_id)
                    
                if(response == 3):
                    print("Press V (View Student Details)")
                    print("Press U (Update Student Details)")     
                    print("Press D (Delete Student Account)")

                    r = input("Your Response -> ")
                    if(r == 'V' or r == 'v'):
                        print("Your Details :-")
                        for i in Library_student.Stu_dummy_data[num]:
                            print(f"{i} -> {Library_student.Stu_dummy_data[num][i]}")

                    if(r == 'U' or r == 'u'):
                        print("Update Details :- ")

                        Updated_data = {
                            "Name":input("Enter Your Updated Name -> "),
                            "Phone":input("Enter Your Updated Phone -> "),
                            "Email":input("Enter Your Updated Email -> "),
                            "Password":input("Enter Your Updated Password -> ")

                        }  
                        n = Library_student.Validation(Updated_data)   
                        if(n == 1):
                            Library_student.Stu_dummy_data[num]['Name'] = Updated_data['Name']
                            Library_student.Stu_dummy_data[num]['Phone'] = Updated_data['Phone']   
                            Library_student.Stu_dummy_data[num]['Email'] = Updated_data['Email']
                            Library_student.Stu_dummy_data[num]['Password'] = Updated_data['Password']

                            Library_student.Library_update()
                            print("Details Updated Successfully :-")
                        else:
                            print("Some Error Occured")    
                    if(r == 'D' or r == 'd'):
                        password = input("Please Enter Password -> ")
                        c = input("Are you sure you want to delete Your Acount (Press Y for Yes OR N for NO) -> ")

                        if Library_student.Stu_dummy_data[num]['Password'] == password:
                            if(c == 'Y' or c == 'y'):
                                Library_student.Stu_dummy_data.pop(num)
                                Library_student.Library_update()
                                print("Account Deleted Successfully :-") 
                                    
                            else:
                                print("Account Deletion Process Stopped :-")

class Library_Librarian:

    Librarian_data = 'Librarian.json'
    Lib_dummy_data = [] 

    try:
        if Path(Librarian_data).exists():
            with open(Librarian_data,'r') as file:
                Lib_dummy_data = json.loads(file.read())
            
        else:
            print("No Such File Existed")
    except Exception as err:
        print("An Error Occured (Please Contact Developer)")
    
    @staticmethod
    def librarian_id():
        num = random.choices(string.digits,k = 6)
        alpha = random.choices(string.ascii_letters,k = 2)
        special = random.choices("#@",k = 1)
        id = num + alpha + special

        return "".join(id)

    @staticmethod
    def Library_Librarina_update():
        with open(Library_Librarian.Librarian_data,'w') as file:
            file.write(json.dumps(Library_Librarian.Lib_dummy_data))
        

    @staticmethod
    def Validation_lib(info):
        if len(info["Phone"]) != 10:
            print("Invalid Phone Number")
        hash = False
        c_hash = 0
        for i in info["Email"]:
            if i == '@':
                hash = True
                c_hash = 1
                return 1
                # break
        if c_hash == 0:
            print("Invalid Email (Please Follow the Registration Process Again)")    

    # Librarian login/register
    def Login_Register_librarian(self):
        print("Press R/r For Registration")
        print("Press L/l for Login")

        check = input("Enter Your Response -> ")

        if(check == 'R' or check == 'r'):
            print("        Register        ")

            info = {
                "Librarian_Id":Library_Librarian.librarian_id(),   
                "Name":input("Enter Your Name -> "),
                "Phone":input("Enter Your Phone No -> "),
                "Email":input("Enter Your Email -> "),
                "Password":input("Create a Password -> ")
            }   

            n = Library_Librarian.Validation_lib(info)

            if(n == 1):
                Library_Librarian.Lib_dummy_data.append(info)
                Library_Librarian.Library_Librarina_update()
                print(f"Please Remember Your Librarian ID -> {info['Librarian_Id']}")
                print("Registration Successfull")

        if(check == 'L' or check == 'l'):
            print("        Login        ")

            data = {
                "Librarian_id":input("Enter Your Librarian ID -> "),
                "Password":input("Enter Your Password -> ")
            }
            check = False
            num = 0
            for i in Library_Librarian.Lib_dummy_data:
                if i['Librarian_Id'] == data['Librarian_id'] and i['Password'] == data["Password"]:
                    print("Login Successfull")
                    check = True
                    break
                num += 1
            if(check != True):
                print("Account Not Found ! (Please Register)")    
                # print(num)

            if check == True:
                print("Press 1 (Add Book)")
                print("Press 2 (Update Book)")
                print("Press 3 (Delete Book)")
                print("Press 4 (Librarian Management)")

                response = int(input("Your Response -> "))  
                B1 = Book()
                if response == 1:
                    B1.AddBook()
                if response == 2:  
                    B1.Update_Book()  
                if response == 3:
                    d = Librarian.Lib_dummy_data
                    B1.Delete_Book(num,d)   
                if response == 4:
                    print("Press V (View Details)") #==========
                    print("Press U (Update Details)")     
                    print("Press D (Delete Account)")

                    r = input("Your Response -> ")
                    if(r == 'V' or r == 'v'):
                        print("Your Details :-")
                        for i in Library_Librarian.Lib_dummy_data[num]:
                            print(f"{i} -> {Library_Librarian.Lib_dummy_data[num][i]}")

                    elif(r == 'U' or r == 'u'):
                        print("Update Details :- ")

                        Updated_data = {
                            "Name":input("Enter Your Updated Name -> "),
                            "Phone":input("Enter Your Updated Phone -> "),
                            "Email":input("Enter Your Updated Email -> "),
                            "Password":input("Enter Your Updated Password -> ")

                        }  
                        n = Library_Librarian.Validation_lib(Updated_data)   
                        if(n == 1):
                            Library_Librarian.Lib_dummy_data[num]['Name'] = Updated_data['Name']
                            Library_Librarian.Lib_dummy_data[num]['Phone'] = Updated_data['Phone']   
                            Library_Librarian.Lib_dummy_data[num]['Email'] = Updated_data['Email']
                            Library_Librarian.Lib_dummy_data[num]['Password'] = Updated_data['Password']

                            Library_Librarian.Library_Librarina_update()
                            print("Details Updated Successfully :-")
                        else:
                            print("Some Error Occured")    
                    elif(r == 'D' or r == 'd'):
                        password = input("Please Enter Password -> ")
                        c = input("Are you sure you want to delete Your Acount (Press Y for Yes OR N for NO) -> ")

                        if Library_Librarian.Lib_dummy_data[num]['Password'] == password:
                            if(c == 'Y' or c == 'y'):
                                Library_Librarian.Lib_dummy_data.pop(num)
                                Library_Librarian.Library_Librarina_update()
                                print("Account Deleted Successfully :-") 
                                    
                            else:
                                print("Account Deletion Process Stopped :-")    
                    else:
                        print("Wrong Alphabet Entered !")


class Book:
    Book_d = 'book.json'
    Book_dummy_data = []

    try:
        if Path(Book_d).exists():
            with open(Book_d,'r') as b_file:
                Book_dummy_data = json.loads(b_file.read())
        else:
            print("No such File Exixts !")
    except Exception as error:
        print("Error Occured (Please Contact Developer)")      
    
    @staticmethod
    def Book_gen_id():
        num = random.choices(string.digits,k = 6)
        alpha = random.choices(string.ascii_letters,k = 2)
        special = random.choices("#@",k = 1)
        id = num + alpha + special

        return "".join(id)

    @staticmethod
    def Book_Update():
        with open(Book.Book_d,'w') as fs:
            fs.write(json.dumps(Book.Book_dummy_data))    

    def AddBook(self):
        book_info = {
            "book_id":Book.Book_gen_id(),
            "title":input("Enter Book Title -> "),
            "Author":input("Enter Book Author -> "),
            "Publisher":input("Enter Publisher Name -> "),
            "price":int(input("Enter Price -> ")),
            "available_copies":int(input("Enter Available copies  "))


        }  

        Book.Book_dummy_data.append(book_info)
        Book.Book_Update()    # Continue From Here
        print("Book Added Successfully :-")

    def Update_Book(self):
        # Ask For book id then Update

        id = input("Enter Book id -> ")
        count  = 0
        found = False
        for i in Book.Book_dummy_data:
            
            if Book.Book_dummy_data[count]['book_id'] == id:    
                book_updated_info = {
                "title":input("Enter Updated Book Title -> "),
                "Author":input("Enter Updated Book Author -> "),
                "Publisher":input("Enter Updated Publisher Name -> "),
                "price":int(input("Enter Updated Price -> ")),
                "available_copies":int(input("Enter Updated Available copies -> "))
    
    
                 }  
    
                Book.Book_dummy_data[count]['Author'] = book_updated_info["Author"]
                Book.Book_dummy_data[count]['Publisher'] = book_updated_info["Publisher"]
                Book.Book_dummy_data[count]['title'] = book_updated_info["title"]
                Book.Book_dummy_data[count]['price'] = book_updated_info["price"]
                Book.Book_dummy_data[count]['available_copies'] = book_updated_info["available_copies"]


    
                Book.Book_Update() 
                print("Book Details Updated Successfully :-")
                found = True   
            count += 1    
        if found != True:  
            print("Book Not Found")    
    
    def Delete_Book(self,num,d):
        password = input("Please Enter Password -> ")
        n = 0
        if d[num]['Password'] == password:
            c = input("Are you sure you want to delete (Press Y for Yes OR N for NO) ->)")
    
            if(c == 'Y' or c == 'y'):
                B_id = input("Enter Book ID -> ")
                
                found = False
                count = 0
                for i in Book.Book_dummy_data:
                    if Book.Book_dummy_data[count]['book_id'] == B_id:
                        found = True
                        
                        Book.Book_dummy_data.pop(count)
                        Book.Book_Update()
                        print("Account Deleted Successfully :-") 
                        break
            
                    count += 1             
            else:
                print("Book Deletion Stopped :-")
        else:
            print("Wrong Password Try Again")        
            
class issue_Book:
    issue_data = 'issue.json'
    issue_dummy_data = []

    try:
        if Path(issue_data).exists():
            with open(issue_data,'r') as i_file:
                issue_dummy_data = json.loads(i_file.read())
        else:
            print("File Not Found ! (Please link a File)")
    except Exception as err:
        print("Error Occured")
    
    @staticmethod
    def issue_id():
        num = random.choices(string.digits,k = 4)

        return "".join(num)
    # @staticmethod
    # def issue_update():
    #     with open(issue_Book.issue_data,'w') as i_file:
    #         i_file.write(json.dumps(issue_Book.issue_dummy_data))  
    @staticmethod
    def issue_update():
        with open(issue_Book.issue_data,'w') as file:
            file.write(json.dumps(issue_Book.issue_dummy_data))        
              


    def Book_issue(self,stu_id):
        print("        Issue Book        ")

        B_id = input("Enter Book Id -> ")
        
        id_found = False
        count = 0
        for i in Book.Book_dummy_data:
            if Book.Book_dummy_data[count]['book_id'] == B_id:
                id_found = True

                print("Book Details :- ")
                for i in Book.Book_dummy_data[count]:
                    if i not in ("available_copies","price"):
                        print(f"{i} - > {Book.Book_dummy_data[count][i]}")   

                response = input("Press Y For Issue Book OR N for Cancelling Request -> ")    

                if response == 'Y' or response == 'y':
                    today = date.today()
                    expiry = today + timedelta(days = 7)
                    
                    i_id = issue_Book.issue_id()     


                    info = {
                        "Student ID":stu_id,
                        "Issue ID":i_id,
                        "Issue Date":str(today),
                        "Return Date":str(expiry), # or expiry.strftime("%d-%m-%Y")
                        "Book Title":Book.Book_dummy_data[count]['title'],
                        "Book ID":Book.Book_dummy_data[count]['book_id'],
                        "Author":Book.Book_dummy_data[count]['Author'],
                        "Publisher":Book.Book_dummy_data[count]['Publisher'],
                    }

                    print("Final Issue Details is as follow :-\n")
                    for i in info:
                        print(f"{i} -> {info[i]}")
                    print(f"Please Remember Your Issue ID :- {i_id}")

                    copies = Book.Book_dummy_data[count]['available_copies']    
                    if copies > 0: 
                        copies -= 1
                        Book.Book_dummy_data[count]['available_copies'] = copies
    
                        issue_Book.issue_dummy_data.append(info)
                        Book.Book_Update()
    
                        issue_Book.issue_update() 
                    else:
                        print("Book Not Available ! (Contact Librarian)")      
                elif response == "n" or response == "N":
                    print("Cancelling Request :- ")
                    break
                else:
                    print("Please Choose Y OR N")     
                    break       

                break
            count += 1    
        if id_found != True:
            print("Book Not Found")
    
    @staticmethod
    def ret_B(b_i,round_):
        count = 0
        for i in Book.Book_dummy_data: # = [{},{},{},{}]
            if i["book_id"] == b_i:
 
                copies = Book.Book_dummy_data[count]['available_copies']  
                if copies >= 0: 
                    copies += 1
                    Book.Book_dummy_data[count]['available_copies'] = copies
                    issue_Book.issue_dummy_data.pop(round_)
                    Book.Book_Update()
                    issue_Book.issue_update()
                print("Book Successfully Returned :- ")   
            count += 1     

    def Return_Book(self,stu_id):
        
        
        count = 0
        found = False
        for i in issue_Book.issue_dummy_data:
            if issue_Book.issue_dummy_data[count]["Student ID"] == stu_id:

                issue_id = input("Enter Issue ID -> ")
                round_ = 0
                for a in issue_Book.issue_dummy_data:
                    if issue_Book.issue_dummy_data[round_]["Issue ID"] == issue_id:
                        print("Book Issue Details :-\n")
    
                        for j in issue_Book.issue_dummy_data[round_]:
                            print(f"{j} -> {issue_Book.issue_dummy_data[round_][j]}")
    
                        today = date.today()
                        return_ = issue_Book.issue_dummy_data[round_]["Return Date"]
                        return_date = datetime.strptime(return_,"%Y-%m-%d").date()
                        print("\n")
                        if today > return_date:
                            # print("Return Date Has Expired")   
    
                            late_date = (today - return_date).days
                            print(f"Return Date Expired -> {late_date} days Ago")
                            print(f"Calculated Fine -> {late_date * 120}")
                            
                            res = input("Press 'R' To RETURN -> ")
                            if res == 'r' or res == 'R':
                                print("Return Request Started....")
                                b_i = issue_Book.issue_dummy_data[round_]["Book ID"]
                                issue_Book.ret_B(b_i,round_)
                                
    
                        elif today < return_date:
                            print(f"Days Left to Return -> {(return_date - today).days}")
    
                            res = input("Do You Want to Return Today ? Press 'R' for Return OR 'N' for No -> ")
                            if res == "R" or res == 'r':
                                print("Return Request Started....")
                                b_i = issue_Book.issue_dummy_data[round_]["Book ID"]
                                issue_Book.ret_B(b_i,round_)
                            elif(res == "N" or res == "n"):
                                print("Cancelling Return Request....")      
    
    
                        else:
                            print("Today is the Last day to RETURN !")    
    
                            res = input("Press R For Return")
                            if res == "R" or res == 'r':
                                b_i = issue_Book.issue_dummy_data[round_]["Book ID"]
                                issue_Book.ret_B(b_i,round_)
                            else:
                                print("Restart The Return Process And Press 'R' Today is the Last Day to Return")    
    
                        found = True         
                        break
                    round_ += 1 
                if found == True:
                    break   
            count += 1     

        if found != True:
            print("No Book Issued On this ID yet :-")
                






         






                
                

        



                


Library = Library_student()
Librarian = Library_Librarian()

print("Welcome To XYZ Library\n")

print("Press 1 (Student Login/Register)")
print("Press 2 (Librarian Login/Regiseter)")

check = int(input("Your Response -> "))

if check == 1:
    Library.Login_Register_student()
if check ==2:
    Librarian.Login_Register_librarian()
    


