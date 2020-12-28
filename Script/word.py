
from docx import Document

document = Document('Текстовый документ.docx')

paragraphs = document.paragraphs
print('Общее количество различных параграфов:', len(paragraphs))

header = paragraphs[0]
print('Выводим заголовок:', header.text)
if header.style.name == 'Heading 1':
    print('Да это же заголовок первого уровня!')

paragraph1 = paragraphs[1]
print('Выводим текст первого абзаца:', paragraph1.text.strip())
paragraph2 = paragraphs[2]
print('Выводим вторую (отформатированную) часть второго абзаца:',
      paragraph2.runs[1].text, end='\n\n')

print('Весь текст документа:')
text = []
for paragraph in document.paragraphs:
    text.append(paragraph.text)
print('\n'.join(text))
# распечатка таблиц
for table in document.tables:
    for row in table.rows:
        for cell in row.cells:
            print(cell.text, "---")
# распечатка таблиц
table1 = document.tables[0]
table2 = document.tables[1]
print(table1.rows[0].cells[1].text.strip())
for stroka in table2.rows:
    print(stroka.cells[1].text.strip(),"+++")