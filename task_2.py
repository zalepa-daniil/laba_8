import glob

with open('1234.py', 'w') as f: pass
with open('f1.py', 'w') as f: pass
with open('notes.txt', 'w') as f: pass

while True:
    pattern = input("Введіть шаблон: ")
    if not pattern: break
        
    found_files = glob.glob(pattern)
    print(f"Результат: {found_files}")
        
