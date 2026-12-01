a=int(input("Enter gyo a: "))
b=int(input("Enter retu b: "))
list=[[0.0]*b for i in range(a)]
#一つずつ要素を入力
for i in range(a):
    for j in range(b):
        list[i][j]=input("Enter number"+ str(i)+","+str(j)+ " : ")
        list[i][j]=float(list[i][j])
print(list)

#行列の積は１つ目の行と２つ目の列の数が同じでないといけないためかける方の行列の列数は入力させない

c=int(input("Enter number c : "))
list1=[[0.0]*c for i in range(b)]
for i in range(b):
    for j in range(c):
        list1[i][j]=input("Enter number"+ str(i)+","+str(j)+ " : ")
        list1[i][j]=float(list1[i][j])

print(list1)

def kakezan(list,list1):
    list2=[[0.0]*c for i in range(a)]
    for i in range(a):
        for j in range(c):
            for k in range(b):
                list2[i][j]+=list[i][k]*list1[k][j]
    return list2
result = kakezan(list, list1)
print("積の行列:")
#下は自由（行の切り替わりでprintlnを使って繰り返しでも良い）
for row in result:
    print(" ".join(map(str, row)))