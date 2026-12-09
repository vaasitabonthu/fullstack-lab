def get_unique_words(sentence):
    punctuation=".,!?;:\"'()-[]"
    clean_text ==""
    for char in sentence.lower():
        if char not in punctuation:
            clean_text+=char
    words=clean_text.split()
    unique_words=set(words)
    return sorted(unique_words)
def main():
    sentence=input("Enter a sentence: ").strip()
    if sentence=="":
        print("Please enter a non-empty sentence.")
        return
    result=get_unique_words(sentence)
    if not result:
        print("No words found.")
        return
    print("\nUnique words in alphabetical order:")
    for word in result:
        print(word)
main()