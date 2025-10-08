# Program to ADD two matrices
rows = int(input("Enter number of rows: "))
cols = int(input("Enter number of columns: "))

print("Enter elements of first matrix:")
matrix1 = []
for i in range(rows):
    row = []
    for j in range(cols):
        val = int(input(f"Element [{i+1},{j+1}]: "))
        row.append(val)
    matrix1.append(row)

print("Enter elements of second matrix:")
matrix2 = []
for i in range(rows):
    row =[]
    for j in range(cols):
        val = int(input(f"Element [{i+1}, {j+1}]:"))
        row.append(val)
    matrix2.append(row)


result = []
for i in range(rows):
    row = []
    for j in range(cols):
        row.append(matrix1[i][j] + matrix2[i][j])
    result.append(row)

print("Result array of addition:")
for r in result :
    print(r)