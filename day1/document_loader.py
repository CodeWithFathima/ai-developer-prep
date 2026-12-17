from pathlib import Path
from pypdf import PdfReader
import logging

logger = logging.getLogger(__name__)
class DocumentLoader:

    def __init__(self, folder_path):
        self.folder_path = Path(folder_path)

    def list_files(self):
        if not self.folder_path.exists():
            raise FileNotFoundError(f"folder not found: {self.folder_path}")
        names = []
        for item in self.folder_path.iterdir():
            if item.suffix == ".txt" or item.suffix == ".pdf":
                names.append(item.name)
        return names
    
    def load_txt(self, file_name):
        path = self.folder_path / file_name
        with open(path,'r',encoding='utf-8') as f:
            return f.read()
        
    def load_pdf(self, file_name):
        path = self.folder_path / file_name
        reader = PdfReader(path)
        all_txt = ""
        for page in reader.pages:
            all_txt += page.extract_text() or ""
        return all_txt
    
    def load_all(self):
        docs = {}
        for name in self.list_files():
            try:
                if name.endswith(".txt"):
                    docs[name] = self.load_txt(name)
                elif name.endswith(".pdf"):
                    docs[name] = self.load_pdf(name)
                logger.info(f"Loaded {name}")
            except Exception as e:
                logger.error(f"Failed to load {name}:{e}")
        return docs
    
    def __str__(self):
        return f'DocumentLoader(folder = {self.folder_path} , files = {len(self.list_files())})'