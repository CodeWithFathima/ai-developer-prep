from pathlib import Path

folder = Path("data")

for item in folder.iterdir():
    # print(item)          # shows each file path
    # print(item.name)     # just the file name, like notes1.txt
    # print(item.suffix)   # the ending, like .txt
    pass

path = "data/notes1.txt"

file = open(path, "r", encoding="utf-8")
text = file.read()
file.close()

# print(text)    

from pypdf import PdfReader
reader = PdfReader("data/sample.pdf")
print(len(reader.pages))
first_page = reader.pages[0]
print(first_page.extract_text())