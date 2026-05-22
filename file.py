# with open("abc.txt",'w') as f:
#     for i in range(5):
#         row = f.write(f"index : {i} \n")
#         print(row)

import csv


# with open("data.csv", 'r') as file:
#     csv_reader = csv.reader(file)
#     header = next(csv_reader) #move pointer to next row 
#     first_row = next(csv_reader)
#     print(header)
    # for row in csv_reader:
    #     print(row)
    
# with open("data.csv", 'r') as file:
#     csv_reader = csv.reader(file)
#     header = next(csv_reader)
#     for row in csv_reader:
#         print(row[1] , end = " ")


#writing data to scv file using csv.writer 
# data = [
#     ['Alice', 30 , 'London'],
#     ['Bob',25,'Paris'],
#     ['Charlie', 35, 'Berlin']
# ]

# file_path = 'output.csv'
# with open(file_path , mode = 'w', newline= '') as file:
#     csv_writer = csv.writer(file)
#     csv_writer.writerow(['Name','Age','City'])
#     entries_frequency = int(input("Enter the number of entries : "))
#     entries = []
#     while len(entries) != entries_frequency:
#         name = input("Enter name : ")
#         age = int(input("Enter age : "))
#         city = input("Enter city : ")
#         entries.append([name , age , city])
#     for row in entries:
#         csv_writer.writerow(row)


