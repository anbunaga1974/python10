source_file = input("Enter the source filename (e.g., input.txt): ")
destination_file = input("Enter the destination filename (e.g., output.txt): ")
with open(source_file, 'r') as file:
    text = file.read()
reversed_text = text[::-1]
with open(destination_file, 'w') as file:
    file.write(reversed_text)
print("File successfully reversed character by character!")
