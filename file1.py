filename = input("Enter the filename (e.g., sample.txt): ")
with open(filename, 'r') as file:
    text = file.read()
    file.seek(0)
    lines = file.readlines()
line_count = len(lines)
word_count = len(text.split())
char_count = len(text)
vowel_count = 0
for char in text:
    if char in "aeiouAEIOU":
        vowel_count += 1
print("\nTotal Lines      :", line_count)
print("Total Words      :", word_count)
print("Total Characters :", char_count)
print("Total Vowels     :", vowel_count)