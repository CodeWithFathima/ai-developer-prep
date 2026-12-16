from document_loader import DocumentLoader

loader = DocumentLoader("data")
# print(loader.folder_path)
# print(loader.list_files())
# print(loader.load_txt("notes1.txt"))
# print(loader.load_pdf("sample.pdf")[:200])
print(loader)

docs = loader.load_all()
for name, text in docs.items():
    print(name ,"=>", text[:100] )
