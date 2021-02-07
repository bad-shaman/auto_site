class avto ():
    "_классс машин_"
    x=100
    y=500
    # cкрыте (приватные атрибуты) конструктор
    def __init__(self,a=0,b=0):
        self.__a=a
        self.__b=b
    #def __chek(a):


    #
    def setAvto (self, a,b):
        self.__a = a
        self.__b = b
        # проверка на соотвествиие типу
        if isinstance(a, int) and isinstance(b ,int):
            print('значения целый', b, a )
        else:
            print('НЕ ЦЕЛОЕ')
    def getAvto(self):
        return self.__a, self.__b

pt=avto()
pt.x=1111
pt.y=22222
pt.setAvto(10.9,20)
#
#print(pt.__dir__())
#print(pt.__class__)
#print(pt.__dict__)
#print(pt.__doc__)

print(pt.__dict__)
#print(pt.getAvto())
print(pt.getAvto())
# принадлежность к классу
#print(isinstance(pt,avto))
print(pt._avto__a)
def fun(values):

    def inner (a):

    return inner+a
df=fun(5)
print(df())
v=fun(10)
print(v())