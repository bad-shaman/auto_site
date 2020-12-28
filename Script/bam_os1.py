import os
print(os.name) # вывод имя  ОС защифрованное
print(os.getenv("TMP")) # определяет путь к переменной среды "TMP"
# os.chdir(r"D:\folder")              # переход к новой диектории
print(os.path.isfile("L:\Git\Script\ddd.py"),"файл или нет") # являеться объект файлом
print(os.path.exists("L:\Git\Script")) # показывает существование пути (тру или фальше)
print(os.getcwd()) # текущий каталог программы

print(os.path.isdir("L:\Git"), "папка или нет")
#os.mkdir(r"L:\Git\Проверка") # создать папку
# os.makedirs(r"D:\folder\first\second\third")       # создание папки в папке

#os.startfile(r"L:\Git\Script\Текстовый документ.docx") # открыть файл
print(os.path.basename("L:\Git\Script\ddd.py")) # выводит название объекта без пути
print(os.path.dirname("D:/folder/test.txt")) # выводит путь к объекту
print(os.path.getsize("L:\Git\Script\Текстовый документ.docx")) # размер файла
#os.rename(r"D:\folder", r"D:\catalog") # перемеиновать каталог
# os.renames(r"D:\folder\first\second", r"D:\catalog\one\two") # переименованиецепочки каталогов

#print(os.listdir(r"L:\Git\Script")) # список файлов в каталоге

# print(os.stat(r"L:\Git\Script\ddd.py"))
print(os.path.split(r"L:\Git\Script\ddd.py")) # отдельно пишет адрес папки и название файла
dd=(os.path.split(r"L:\Git\Script\ddd.py"))
print(dd[0],'словарь')

print(os.path.join(r"D:\folder", "test.txt")) # cоединяет папку и файл
