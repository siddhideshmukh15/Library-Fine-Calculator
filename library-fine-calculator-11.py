records = []

while True:
    print("\n===== LIBRARY FINE MANAGEMENT SYSTEM =====")
    print("1. Calculate Fine")
    print("2. View All Records")
    print("3. Pay Fine")
    print("4. Search Student")
    print("5. Delete Record")
    print("6. Fine Summary")
    print("7. View Unpaid Records")
    print("8. view paid Records")
    print("9.update record")
    print("10.sort by highest fine")
    print("11. Count Book Records")
    print("12. Return Book")
    print("13. Highest and lowest Fine")
    print("14. Generate payment Receipt")
    print("15. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        student = input("Enter student name: ")
        book = input("Enter book name: ")
        days = int(input("Enter late days: "))

        if days < 0:
            print("Invalid days!")
        else:
            if days == 0:
                fine = 0
            elif days <= 5:
                fine = days * 2
            elif days <= 10:
                fine = 10 + (days - 5) * 5
            else:
                fine = 35 + (days - 10) * 10

            records.append([student, book, days, fine, "Unpaid"])

            print("Fine calculated!")
            print("Total Fine: Rs.", fine)

    elif choice == "2":
        if len(records) == 0:
            print("No records found.")
        else:
            for i, record in enumerate(records, 1):
                print("\nRecord:", i)
                print("Student:", record[0])
                print("Book:", record[1])
                print("Late Days:", record[2])
                print("Fine: Rs.", record[3])
                print("Status:", record[4])

    elif choice == "3":
        if len(records) == 0:
            print("No records found.")
        else:
            for i, record in enumerate(records, 1):
                print(i, record[0], "-", record[1],
                      "- Rs.", record[3], "-", record[4])

            number = int(input("Enter record number to pay: "))

            if 1 <= number <= len(records):
                if records[number - 1][4] == "Unpaid":
                    records[number - 1][4] = "Paid"
                    print("Fine paid successfully!")
                else:
                    print("Already paid.")
            else:
                print("Invalid number.")

    elif choice == "4":
        name = input("Enter student name: ")
        found = False

        for record in records:
            if record[0].lower() == name.lower():
                print("Student:", record[0])
                print("Book:", record[1])
                print("Fine: Rs.", record[3])
                print("Status:", record[4])
                found = True

        if found == False:
            print("Record not found.")

    elif choice == "5":
        if len(records) == 0:
            print("No records to delete.")
        else:
            for i, record in enumerate(records, 1):
                print(i, record[0], "-", record[1])

            number = int(input("Enter record number to delete: "))

            if 1 <= number <= len(records):
                records.pop(number - 1)
                print("Record deleted!")
            else:
                print("Invalid number.")

    elif choice == "6":
        total = 0
        paid = 0
        pending = 0

        for record in records:
            total += record[3]

            if record[4] == "Paid":
                paid += record[3]
            else:
                pending += record[3]

        print("\n===== FINE SUMMARY =====")
        print("Total Records:", len(records))
        print("Total Fine: Rs.", total)
        print("Paid Amount: Rs.", paid)
        print("Pending Amount: Rs.", pending)

    elif choice == "7":
        found = False

        for i, record in enumerate(records, 1):
            if record[4] == "Unpaid":
                print(i, record[0], "-", record[1],
                      "- Rs.", record[3])
                found = True

        if found == False:
            print("No unpaid records.")

    elif choice =="8":
        found=False
        for i, record in enumerate(records,1):
            if record[4]=="paid":
                print(i,record[0],"-",record[1],"-Rs",record[3])
            found=True
        if found==False:
            print("No paid records.")

    elif choice=="9":
        if len(records)==0:
            print("no records found.")
        else:
            for i,record in enumerate(records,1):
                print(i,record[0],"-",record[1])
                number=int(input("Enter record number to update:"))

                if 1<= number <=len(records):
                    record=records[number - 1]

                    if record[4]=="unpaid":
                        record[0]=input("Enter new student name:")
                        record[1]=input("Enter new book name:")
                        record[2]=int(input("Enter new late days:"))
                        days=record[2]

                        if days==0:
                            fine=0
                        elif days<=5:
                            fine=days*2
                        elif days<=10:
                            fine=10+(days-5)*5
                        else:
                            fine=35+(days-10)*10

                            record[3]=fine
                            print("Record updated successfuly!")
                    else:
                        print("paid records cannot be updated.")
                else:
                    print("Invalid number.")
    elif choice=="10":
        if len(records)==0:
            print("No records found.")
        else:
            records.sort(key=lambda x:x[3],reverse=True)
            print("\n==== RECORDS SORTED BY FINE====")
            for i,record in enumerate(records,1):
                print(i,record[0],"-",record[4])

    elif choice=="11":
        print("Total book records:",len(records))

    elif choice =="12":
        try:
            record_id=int(input("Enter Record ID:"))
            found=False

            for record in records:
                if record[0]==record_id:
                    found=True
                    if record[6]=="Returned":
                        print("Book returned successfully!")
                        break
                    if not found:
                        print("Record not found.")
        except ValueError:
            print("Enter a valid Record ID:")

    elif choice=="13":
        if not records:
            print("No records found.")
        else:
            highest=max(records,key=lambda x:x[4])
            lowest=min(records,key=lambda x: x[4])
            print("\n Highest Fine. ")
            print(highest[1],"-",highest[2],"- rs",highest[4])
            print("\n Lowest Fine:")
            print(lowest[1],"-",lowest[2],"- rs",lowest[4])
    
    elif choice == "14":
        if len(records) == 0:
            print("No records found.")
        else:
            for i, record in enumerate(records, 1):
                print(i, record[0], "-", record[1],
                  "- Rs.", record[3], "-", record[4])

        try:
            number = int(input("Enter record number: "))

            if 1 <= number <= len(records):
                record = records[number - 1]

                if record[4] == "Paid":
                    print("\n===== PAYMENT RECEIPT =====")
                    print("Receipt No:", number)
                    print("Student:", record[0])
                    print("Book:", record[1])
                    print("Late Days:", record[2])
                    print("Amount Paid: Rs.", record[3])
                    print("Payment Status: Paid")
                    print("===========================")
                else:
                    print("Payment is still pending.")

            else:
                print("Invalid record number.")

        except ValueError:
            print("Enter a valid number.")

    


    elif choice == "15":
        print("Thank you for using Library Fine Management System!")
        break

    else:
        print("Invalid choice!")