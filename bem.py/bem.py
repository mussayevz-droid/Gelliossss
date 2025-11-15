import re

file_path = r"regular\mocdata.txt"


with open(file_path, "r", encoding="utf-8") as f:
    text = f.read()

name_surname = re.findall(r'\b([A-Z][a-z]+)\s+([A-Z][a-z]+)\b', text)
file_types = re.findall(r'\.\w+', text)
file_types = [ft[1:] for ft in file_types]

names = [ns[0] for ns in name_surname]
surnames = [ns[1] for ns in name_surname]

with open("name.txt", "w", encoding="utf-8") as f:
    f.write("\n".join(names))

with open("surname.txt", "w", encoding="utf-8") as f:
    f.write("\n".join(surnames))

with open("typeFile.txt", "w", encoding="utf-8") as f:
    f.write("\n".join(file_types))

print("Файлы name.txt, surname.txt и typeFile.txt созданы")