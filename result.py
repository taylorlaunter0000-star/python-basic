import csv

filename = 'result.csv'

#roll number list to avoid duplicate roll no 
rollno_list = []

# fetch roll number from old path 
def create_file():
    try:
        with open(filename, mode='r') as file:
            csv_reader = csv.DictReader(file)
            for row in csv_reader:
                rollno_list.append(int(row['rollno']))
    except FileNotFoundError:
        print("file not found , creating new file with header.......")
        with open(filename, mode='w', newline= '' ) as file:
            csv_writer = csv.writer(file)
        
            csv_writer.writerow(['name','age','address','rollno','maths','english','science',
                            'totalmarks','percentage','status'])  
    

def append_entries():
    create_file()
    with open(filename , mode = 'a', newline= '') as file:
        csv_writer = csv.writer(file)
        
        entries_frequency = int(input("Enter the number of entries : "))
        entries = []
        while len(entries) != entries_frequency:
            name = input("Enter name : ")
            
            age = int(input("Enter age : "))
            if age < 1 or age > 100:
                print("Enter valid age between (0 - 120): ")
                continue
            
            address = input("Enter address : ")
            
            rollno = int(input("Enter roll no : "))
            if rollno in rollno_list:
                print("this roll number is already taken")
                continue
            if rollno < 1 or rollno > 50:
                print("Enter roll no between 1-50 : ")
                continue
            rollno_list.append(rollno)
            
            
            math_mark = int(input("Enter math mark : "))
            if math_mark < 0 or math_mark > 100:
                print("Enter valid marks between 1 -100") 
                continue
            
            english_mark = int(input("Enter english mark : "))
            if english_mark < 0 or english_mark > 100:
                print("Enter valid marks between 1 -100") 
                continue
            
            science_mark = int(input("Enter science mark : "))
            if science_mark < 0 or science_mark > 100:
                print("Enter valid marks between 1 -100") 
                continue
            
            total_marks  = math_mark + english_mark + science_mark 
            
            percentage = round((total_marks / 300) * 100 , 2)
            
            pass_status = "Pass"
            if math_mark < 40 or english_mark < 40 or science_mark < 40:
                pass_status = "Fail"
                
            entries.append([name , age ,address,  rollno , math_mark , english_mark , science_mark ,total_marks, percentage, pass_status])
        
        for row in entries:
            csv_writer.writerow(row)
        
def print_file():
    with open("result.csv", 'r') as file:
        csv_reader = csv.reader(file)
        for row in csv_reader:
            print(row )

#find by roll no 
def find_by_rollno(roll_no):
    if roll_no < 0 or roll_no > 50: 
        return -1 
    with open(filename, mode='r') as file:
        csv_reader = csv.DictReader(file)
        for row in csv_reader:
            if int(row['rollno']) == roll_no:
                return row
    return -1

def find_by_name(name):
    student_list = []
    with open(filename , mode='r') as file:
        csv_reader = csv.DictReader(file)
        for row in csv_reader:
            if row['name'].strip().lower() == name.strip().lower():
                student_list.append(row)
        return student_list

def result_format(file):
    print("=" * 60)
    print(' ' * 27  + "RESULT" + " " * 27)
    print("=" * 60)
    print("\n[ Student Information ]")
    print('-' * 60)
    
    print(f'Name     : {file['name']}')
    print(f'Age      : {file['age']}')
    print(f'Adress   : {file['address']}')
    print(f'Roll No  : {file['rollno']}')
    
    print("\n[ MARKS DETAILS ]")
    print('-' * 60 + '\n')
    print(f"| {'Subject':18} | {'Marks':13} |")
    print(f"| {'Maths':18} | {file['maths']:13} |")
    print(f"| {'English':18} | {file['english']:13} |")
    print(f"| {'Science':18} | {file['science']:13} |")
    
    print("\n[ SUMMARY ]")
    print('-' * 60)
    print(f'Toal marks : {file['totalmarks']}')
    print(f'Percentage : {file['percentage']}')
    print(f'Status     : {file['status']}')
    
            

while True:
    print("\n-------------File Driven Menu-------------")
    print('\n 1. Create File \n 2. Append entries \n 3. Print file \n 4. Find by roll number\n 5. Find by name \n 6. Print Result by roll no \n 7. Exit')
    number = int(input("Enter the number for operation : "))
    if number == 7:
        break
    
    if number < 1 or number > 7:
        print("Enter valid input number for operation ")
        continue
    
    if number == 1:
        create_file()
        print("File created succesfully with header ")
        
    elif number == 2:
        append_entries()
        print("One entries appended succesfully ")
    elif number == 3:
        print_file()
        
    elif number == 4:
        roll_no = int(input("Enter the roll number to search : "))
        found_result = find_by_rollno(roll_no)
        if found_result != -1:
            print(found_result)
        else:
            print("Not found")
    
    elif number == 5:
        name = input("Enter name to search student : ")
        result_list = find_by_name(name)
        for result in result_list:
            print(result)

    elif number == 6:
        roll_no = int(input("Enter the roll number to print result : "))
        found_result = find_by_rollno(roll_no)
        if found_result != -1:
            result_format(found_result)
            
        else :
            print("Student not found with given roll no ")