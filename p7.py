text = input("Enter a sentence: ")
# Check starting and ending substrings
prefix = input("Enter the starting substring: ")
suffix = input("Enter the ending substring: ")
print("Starts with", prefix, ":", text.startswith(prefix))
print("Ends with", suffix, ":", text.endswith(suffix))
# Check whether a word exists
word = input("Enter a word to search: ")
if word in text:
 print("The word exists in the sentence.")
else:
 print("The word does not exist in the sentence.")
 str1 = input("Enter the first string: ")
str2 = input("Enter the second string: ")
if str1 == str2:
 print("Both strings are equal.")
else:
 print("The strings are not equal.")
# Replace a word
old_word = input("Enter the word to replace: ")
new_word = input("Enter the replacement word: ")
modified_text = text.replace(old_word, new_word)
words = modified_text.split()
result = "-".join(words)
# Display formatted output using f-strings
print(f"Original sentence: {text}")
print(f"Modified sentence: {modified_text}")
print(f"Hyphen-separated sentence: {result}")
