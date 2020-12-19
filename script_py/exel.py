import pandas as pd

files = ['https://github.com/asaydn/test/raw/master/january.xlsx',
         'https://github.com/asaydn/test/raw/master/february.xlsx',
         'https://github.com/asaydn/test/raw/master/march.xlsx']
merger = pd.DataFrame()
# часть вторая
for file in files:
    df = pd.read_excel(file, skiprows=3)
    merger = merger.append(df, ignore_index=True)

# сохраняем
merger.to_excel('merger.xlsx')