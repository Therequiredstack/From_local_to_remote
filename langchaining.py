import warnings 
warnings.filterwarnings("ignore")

import langchain_core 
import os


langchain_folder = os.path.dirname(langchain_core.__file__)

print("Scanning folder:", langchain_folder)
print("Is directory?", os.path.isdir(langchain_folder))





