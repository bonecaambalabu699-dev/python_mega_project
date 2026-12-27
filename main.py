import json
import os
os.system('cls')

#--------------------------------------------------------------------------
with open("D:\study\py_mega_project\student_management_system\database.json","r") as f:
    data = json.load(f)

print(data["student"][2]["new_student"]["name"][0])

with open("D:\study\py_mega_project\student_management_system\database.json","w") as f:
    json.dump(data,f,indent=4)


"""
meko tatti ke experience ko list me , update krna hai run
"""