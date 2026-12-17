# find libary or module         download a csv file from the internet  
# or do the bag game but with a star instead
dictionary={}
print("1. Insert word and meaning")
print("2. Display all words and meanings")
print("3. Delete a word")
print("4. Get meanings")
print("5. Exit")
while True:
    option=input("pick a number 1-5")
    if option=="1":
        word=input("whats the word you would like to add")
        meaning=input("what is the meaning of the given word "+word)
        dictionary[word]=meaning
    elif option=="2":
        print(dictionary)
    elif option=="3":
        word=input("what is the word you want to delete")
        if word in dictionary:
            dictionary.pop(word)
            print("it is deleted form the dictionary")
        else:
            print("this word isnt in the dictionary")
    elif option=="4":
        meaning=input("enter the word whos meaning you want")
        print(dictionary[meaning])
    elif option=="5":
        break