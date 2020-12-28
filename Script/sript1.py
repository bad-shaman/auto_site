# импортируем библиотеку и создаем переменные
from openpyxl.utils.dataframe import dataframe_to_rows # библиотека для работы с датафреймом
import pandas as pd
import openpyxl

files = ["L:/Git/Script/ad.xlsx"]  # укажите здесь путь к файлам
values = []  # сюда пишем данные из ексель
val=[]
# пишем цикл
for file in files:  # цикл до конца файла
    wb = openpyxl.load_workbook(file)  # открываем файл ексель /переменная wd/

    sheet = wb['Лист1']  # переменной /sheet/ присваиваем значения листа ексель /'Лист1'/
    value = sheet['F8'].value  # извлекаем данные из ячейки /F8/
    value1 = sheet['F4'].value
    vals=sheet.cell(row=1, column=1).value # считывание значение по значению записи и поля (столбца)
    #ddd=sheet.cell(row=1, column=2).value)
    sheet['F4'] = 'Проверка' # добавить данные в ячейку

    # блок распечатывает данные в листе 'A1':'B3'
    all_rows = sheet['A1':'B3']
    for row in all_rows:
        for cell in row:
            print(cell.value)

    #vals=sheet.range('A1:A5')
    #vals = [v[0].value for v in sheet.range('A1:A5')]
    #val.append(vals)
    wb.save(file) # запись данных
    values.append(value)  # добавляем в массив
    #print(all_rows)
    #print(value, value1,vals)
