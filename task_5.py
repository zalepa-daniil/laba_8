lines = []
while True:
    line = input()
    
    if line == "":
        break
    
    lines.append(line)

text_content = "\n".join(lines)

with open('input.txt', 'w') as f:
    f.write(text_content)

with open('input.txt', 'r') as f:
    text = f.read()

words = text.split()
unique_words = set(words)
print(f"Різних слів у тексті: {len(unique_words)}")

