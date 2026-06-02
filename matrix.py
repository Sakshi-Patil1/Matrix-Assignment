import numpy as np

# first matrix
print("Matrix A")
r1 = int(input("Enter number of rows: ")) #input from user number of rows of first matrix
c1 = int(input("Enter nymber of columns: ")) #input from user number of columns of first matrix
A = [] #at starting empty matrix is created
print("Enter elements for matrix A:") #user input for data inside the matrix
for i in range(r1): #for loop executes r1(No. of rows) times 
    row = [] #initially created empty row
    for j in range(c1): #for loop runs for each column
        row.append(int(input())) #take users input and store in row 
    A.append(row) #after completion of one row add this row in matrix

# second Matrix
print("\nEnter Matrix B")
r2 = int(input("Enter rows: "))
c2 = int(input("Enter columns: "))
B = []
print("Enter elements:")
for i in range(r2):
    row = []
    for j in range(c2):
        row.append(int(input()))
    B.append(row)

# Convert to NumPy arrays
A = np.array(A) #converts matrix into numpy array
B = np.array(B)

# Menu
print("\n----- MENU -----")
print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Inverse of Matrix A")
print("5. Inverse of Matrix B")

choice = int(input("Enter your choice: ")) #user select/give choice of operation

# Addition
if choice == 1:
    if A.shape == B.shape: #it cheaks the size of both matrices are same or not
        print("\nAddition Result:")
        print(A + B) #perform addition
    else:
        print("Addition not possible")

# Subtraction
elif choice == 2:
    if A.shape == B.shape: #it cheaks the size of both matrices are same or not
        print("\nSubtraction Result:")
        print(A - B) #perform subtraction
    else:
        print("Subtraction not possible")

# Multiplication
elif choice == 3:
    if c1 == r2: #this condition cheaks the multiplication condition
        print("\nMultiplication Result:")
        print(np.matmul(A, B)) #perform multiplication
    else:
        print("Multiplication not possible")

# Inverse A
elif choice == 4:
    if r1 == c1: #it cheaks the user's input matrix is square matrix or not
        try:
            print("\nInverse of Matrix A:")
            print(np.linalg.inv(A)) #perform inverse
        except:
            print("Inverse does not exist")
    else:
        print("Matrix A is not square")

# Inverse B
elif choice == 5:
    if r2 == c2:
        try:
            print("\nInverse of Matrix B:")
            print(np.linalg.inv(B))
        except:
            print("Inverse does not exist")
    else:
        print("Matrix B is not square")
else:
    print("Invalid Choice")