paragraph = ["I", "am ", "Prabal Kumar"]

'''
for sentence in paragraph:
    for words in sentence.split():
        output.append(words)

print(output)
'''

output = [word for sent in paragraph for word in sent.split()]
print(output)
