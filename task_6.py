lines = []
while True:
    line = input()
    if line == "":
        break
    lines.append(line)

user_text = "\n".join(lines)

with open('input.txt', 'w') as f:
    f.write(user_text)
with open('input.txt', 'r') as f:
    text = f.read()

words = text.split()

longest_word = max(words, key=len)
print(f"Найдовше слово: {longest_word}")


































