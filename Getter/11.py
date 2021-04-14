def d(*args): #неименнованны
    print(args)

d(1,2)
d(1,3,455)
def dd(**kwargs):
    print(kwargs)
    spisok=[]
    znazen=[]
    for key, value in kwargs.items():
        spisok.append(key)
        znazen.append(value)
    kwargs=kwargs
    print(kwargs,"**", spisok)
    print("значение", znazen)

dd(x=10,y=20, z=40)
print(dd.__dict__)