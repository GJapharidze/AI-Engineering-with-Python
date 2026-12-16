sentence = "Python is an interesting programming language"
print("Length of sentence is", len(sentence))
print("first ten symbols are:", sentence[:10])
print("last ten symbols are:", sentence[-10:])
newSentence = sentence.replace("interesting", "powerful")
print(newSentence.upper())
print(newSentence.lower())