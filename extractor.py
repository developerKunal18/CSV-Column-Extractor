import csv

filename = input("Enter CSV file name: ")
column_name = input("Enter column name: ")

try:
    with open(filename, "r") as file:
        reader = csv.DictReader(file)

        print(f"\nValues in '{column_name}':\n")

        for row in reader:
            if column_name in row:
                print(row[column_name])
            else:
                print("Column not found")
                break

except FileNotFoundError:
    print("File not found.")
