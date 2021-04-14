zislo = input("введите число")
print(zislo)
st = str(zislo)
massiv = []
massiv1 = []
massiv2 = []

for i in st:
    massiv.append(int(i))
    massiv1.append(int(i))
j = 1
i = 0
indexx = 0
for i in range(len(massiv)):
    massiv[i]
    for j in range(len(massiv)):
        if massiv[i]>=massiv[j]:
            ins=i
        else:
            ss=massiv[i]
            s1=massiv[j]
            massiv[j]=ss
            massiv[i]=s1
            ins=massiv[i]

    step=massiv[i]
    if not massiv2:
        massiv2.append(step)
print(massiv2)
print(massiv)



# while i < len(massiv):
# #     if step>=massiv[i]:
# #         pass
# #     else:
# #         step=massiv[i]
# #         indexx=i
# #     i+=1
# # massiv2.append(step)
# # print(massiv2)
# # print("index",indexx)
