rows1 = int(input("Enter number of rows for first matrix: "))
cols1 = int(input("Enter number of columns for first matrix: "))

rows2 = int(input("Enter number of rows for second matrix: "))
cols2 = int(input("Enter number of columns for second matrix: "))

if(cols1 != rows2):
    print("Error! Matrix multiplication not possible with given dimensions.")
else:
    print("Enter elements of first matrix:")
    matrix1 = []
    for i in range(rows1):
        row = []
        for j in range(cols1):
            val = int(input(f"Element [{i+1},{j+1}]: "))
            row.append(val)
        matrix1.append(row)

    print("Enter elements of second matrix:")
    matrix2 = []
    for i in range(rows2):
        row = []
        for j in range(cols2):
            val = int(input(f"Element [{i+1},{j+1}]: "))
            row.append(val)
        matrix2.append(row)

    result = [[0 for _ in range(cols2)] for _ in range(rows1)]

    for i in range(rows1):
        for j in range(cols2):
            for k in range(cols1):
                result[i][j] += matrix1[i][k] * matrix2[k][j]

    print("Resultant matrix after multiplication:")
    for r in result:
        print(r)