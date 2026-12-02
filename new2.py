matrix=[]
plusorprob=input("Enter + or * : ")

while True:
    line = input()
    if line == "":
        break
    row = list(map(float, line.split()))
    matrix.append(row)

for i in range(len(matrix)):
    print(matrix[i])



matrix1=[]

while True:
    line = input()
    if line == "":
        break
    row = list(map(float, line.split()))
    matrix1.append(row)
for i in range(len(matrix1)):
    print(matrix1[i])



if(plusorprob=="*"):
    if(len(matrix[0]) != len(matrix1)):
        print("行列の乗算はA*Bに於いてAの列数とBの行数が同じでないといけません。")
        exit()
    else:
        result=[[0.0]*len(matrix1[0]) for i in range(len(matrix))]
        for i in range(len(matrix)):
            for j in range(len(matrix1[0])):
                for k in range(len(matrix1)):
                    result[i][j]+=matrix[i][k]*matrix1[k][j]
        for i in range(len(result)):
            print(result[i])
if(plusorprob=="+"):
    if(len(matrix) != len(matrix1) or len(matrix[0]) != len(matrix1[0])):
        print("行列の加算はA+Bに於いてAとBの行数と列数が同じでないといけません。")
        exit()
    else:
        result=[[0.0]*len(matrix[0]) for i in range(len(matrix))]
        for i in range(len(matrix)):
            for j in range(len(matrix[0])):
                result[i][j]=matrix[i][j]+matrix1[i][j]
        for i in range(len(result)):
            print(result[i])            