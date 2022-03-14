class Iter:
    def __init__(self, limit):
        self.lim=limit
        self.conter=0
    def __next__(self):
        if self.conter<self.lim:
            self.conter+=1
            return self.conter
        else:
            raise StopIteration
    def __iter__(self):
        return self
ss=Iter(5)

# for ss1 in ss:
#     print(ss1)
# y=5
# x=(y*y,y+2)
# print(dir(x))
# print(type(x))
def generatot(sd):
    sd+=1
    print("####",sd)
    yield sd
nn=generatot(3)
n2=generatot(2)
# print(next(generatot(7)))
# print(generatot(2))
# print(dir(generatot))
# print(nn)
# # print(next(n2))
# # print(next(n2))
# print(dir(n2))
# print(next(n2))
# print(type(generatot))
df=[1,2,3,4]

for i,y in enumerate(df,start=2):
    print(i)
    print(y)

fg="cтоп"
dd=list(enumerate(fg,-1))
print(dd)