import numpy as np

# Sample data:

machines = np.array([
    "CNC Machine",
    "Drilling Machine",
    "Milling Machine",
    "Cutting Machine",
    "Grinding Machine"
])

machine_ids = np.array([101, 102, 103, 104, 105])

days = np.array([
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday"
])

# Production data (units manufactured)
production = np.array([
    [120, 135, 128, 140, 132, 110, 100],
    [95,  100, 105,  98, 110,  90,  85],
    [150, 145, 155, 160, 148, 130, 125],
    [80,   85,  78,  90,  88,  75,  70],
    [110, 115, 108, 120, 118, 100,  95]
])

# Machine downtime (minutes)
downtime = np.array([
    [20, 15, 25, 10, 18, 30, 35],
    [40, 35, 30, 45, 25, 50, 55],
    [10, 15,  8, 12, 20, 25, 30],
    [60, 55, 65, 45, 50, 70, 75],
    [25, 20, 30, 15, 18, 35, 40]
])

# Defective products
defects = np.array([
    [3,  2,  4,  2,  3,  5,  4],
    [5,  4,  3,  6,  4,  7,  6],
    [2,  3,  2,  1,  3,  4,  3],
    [8,  7,  9,  6,  7, 10,  9],
    [4,  3,  5,  3,  4,  6,  5]
])

# --------------------------------- Data over ------------------------------------------------- #

print("===========================================================")
print("\t\t INDUSTRIAL PRODUCTION REPORT \t\t\t\t")
print("===========================================================")

def display_all(machine_ids,days,machines,production,downtime,defects):
    for i in range(len(machine_ids)):
        print(f"machine id:{machine_ids[i]} \t machine name:{machines[i]}\n")
        for j in range(len(days)):
            print(f"\n{days[j]}:")
            print(f"production:{production[i,j]}")
            print(f"downtime:{downtime[i,j]}")
            print(f"defect:{defects[i,j]}")
    
        print("------------------//-------------------------------")

def machine_search(machine_ids,days,production,downtime,defects,machines):
    print("Search for a Machine with id:")
    try:
        mach=int(input("Enter machine id:"))
    except ValueError:
        print("enter a integer value")
        return
    try:
        index=np.where(machine_ids==mach)[0]
        print(f"machine id:{machine_ids[index][0]}\t\tmachine name:{machines[index][0]}")
        for i in range(len(days)):
            print(f"{days[i]}:")
            print(f"production:{production[index,i][0]}")
            print(f"downtime:{downtime[index,i][0]}")
            print(f"defect:{defects[index,i][0]}")
            print("\n")
    
    except IndexError:
        print("enter valid machine id")

def main():
    choose=int(input("Choose from menu:\n1. display information \n2.search machine \n3.main menu\n "))
    if choose==1:
        display_all(machine_ids,days,machines,production,downtime,defects)

    elif choose==2:
        machine_search(machine_ids,days,production,downtime,defects,machines)

    elif choose==3:
        main()

    else:
        print("invalid option")


main()
