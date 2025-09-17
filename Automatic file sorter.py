#Import tool
import os,shutil

#Copy address of folder
path = r"C:/Users/Administrator/Documents/python sorter project/"

#Print all the files in the path
print(os.listdir(path))

#Create folders for each file type
folder_name = ["PDF","Document","Power_bi","Excel"]
for folder in folder_name:
    if not os.path.exists(path + folder):
        os.makedirs(path + folder)

#Build a file sorter to sort each file type to it's respective folder
file_name = os.listdir(path)
for file in file_name:
    if ".pdf" in file and not os.path.exists(path + "PDF/" + file):
        shutil.move(path + file, path + "PDF")
    elif ".docx" in file and not os.path.exists(path + "Document/" + file):
        shutil.move(path + file, path + "Document")
    elif ".pbix" in file and not os.path.exists(path + "Power_bi/" + file):
        shutil.move(path + file, path + "Power_bi")
    elif ".xlsx" in file and not os.path.exists(path + "Excel/" + file):
        shutil.move(path + file, path + "Excel")
