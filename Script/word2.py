import docx

doc = docx.Document('Текстовый документ.docx')

# количество абзацев в документе
print(len(doc.paragraphs),'количество абзацев в документе')

# текст первого абзаца в документе
print(doc.paragraphs[0].text,'текст первого абзаца в документе')

# текст второго абзаца в документе
print(doc.paragraphs[1].text,' текст второго абзаца в документе')

# текст первого Run второго абзаца
print(doc.paragraphs[1].runs[0].text,'текст первого Run второго абзаца')

