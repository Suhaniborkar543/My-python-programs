text = input("Enter a sentence: ")
# Count occurrences
char = input("Enter a character to count: ")
print("Character occurrences:", text.count(char))
sub = input("Enter a substring to count: ")
print("Substring occurrences:", text.count(sub))
old_word = input("Enter the word to replace: ")
new_word = input("Enter the new word: ")
modified_text = text.replace(old_word, new_word)
print("Modified sentence:", modified_text)
words = text.split()
print("Words:", words)
# Join words using a hyphen
joined_text = "-".join(words)
print("Hyphen-separated sentence:", joined_text)
# Remove leading and trailing spaces
print("Sentence without extra spaces:", text.strip())
print("Title case:", text.title())
