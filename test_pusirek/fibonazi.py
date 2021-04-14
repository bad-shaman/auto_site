zislo=input("Введите целое числоФибоначи")
arh=[]
arh[0]=0
arh[1]=1
i=2
print()
for i in zislo:
    arh[i]=arh[i-1]+arh[i-2]
    print(arh[i])
print(arh[zislo],"*****")