# загрузка даных из сети в файл ексель
import pandas as pd

if __name__ == '__main__':
    print('Ураааа')
# часть первая


files = ['https://github.com/asaydn/test/raw/master/january.xlsx',
         'https://github.com/asaydn/test/raw/master/february.xlsx',
         'https://github.com/asaydn/test/raw/master/march.xlsx']
merger = pd.DataFrame()# cоздаем фрейм
# часть вторая
for file in files:
    df = pd.read_excel(file, skiprows=3)
    merger = merger.append(df, ignore_index=True)

# сохраняем
merger.to_excel('merger.xlsx')