import glob
import os

filenames = [
    "exercises.py",
    "namespace.py",
    "some_module.py",
    "locales_print.py",
    "bottle.py"
]

for name in filenames:
    with open(name, 'w') as f:
        pass

pattern = input().strip()

files = glob.glob(pattern)
files.sort(key=os.path.getmtime)
excluded_files = [
    "task_1.py", 
    "task_2.py", 
    "task_3.py", 
    "task_4.py", 
    "f1.py", 
    "notes.txt"
]

for file in files:
    if file not in excluded_files:
        print(file)

        