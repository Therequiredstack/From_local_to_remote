from langchain_community.document_loaders import UnstructuredPDFLoader
from pathlib import Path


class LoaderExtraction():
    def __init__(self):
     file_path = Path("ABPPY0816J-2025 (1).pdf")
     usd = UnstructuredPDFLoader(
      file_path=file_path,
      mode="paged" ,
      strategy="hi_res",
      infer_table_structure=True
    )
     docs = usd.load()
     self.string = ""
     for i in docs:
       self.string = self.string + i.page_content




    
    






