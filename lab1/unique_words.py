def unique_words(sentence):
    sentence = sentence.lower()
    words = sentence.split()
    return sorted(set(words))
sentence = input("Enter a sentence: ")
result = unique_words(sentence)
if result:
    print("Unique words:", result)
else:
    print("Empty input")
