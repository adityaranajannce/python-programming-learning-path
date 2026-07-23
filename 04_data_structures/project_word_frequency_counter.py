# Mini Project: Word Frequency Counter
text = input("Enter a sentence: ")
words = text.lower().split()

freq = {}
for word in words:
    if word in freq:
        freq[word] = freq[word] + 1
    else:
        freq[word] = 1

print("\nWord Frequency:")
for word, count in freq.items():
    print(word, ":", count)
