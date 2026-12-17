from pathlib import Path
from document_loader import DocumentLoader
import logging

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
data_folder = Path(__file__).parent / "data"
loader = DocumentLoader(data_folder)
print(loader)# print(loader.folder_path)
# print(loader.list_files())
# print(loader.load_txt("notes1.txt"))
# print(loader.load_pdf("sample.pdf")[:200])

docs = loader.load_all()
for name, text in docs.items():
    print(name ,"=>", text[:100] )
