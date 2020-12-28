
# Import pandas
import pandas as pd

# Assign spreadsheet filename to `file`
file = "L:/Git/Script/ad.xlsx"

# Load spreadsheet
xl = pd.ExcelFile(file)

# Print the sheet names
print(xl.sheet_names)

# Load a sheet into a DataFrame by name: df1
df1 = xl.parse('Лист2') # ЗНАЧЕНИЯ ВСЕГО ЛИСТА
print(df1)