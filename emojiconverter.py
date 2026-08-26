message = input(">")
words = message.split(' ')
emojis = {
    ":)" : "😀",
    ":(" : "🙁",
    "flowers" : "🌺",
    "lol" : "😂"

}
output = ""
for word in words:
    output += emojis.get(word, word) + " "
print(output)