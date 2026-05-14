'''Change the value of an item'''

"""
myList = [1, 2, 3, 4, 5]
index = 0
for i in range(index,len(myList)):
    index = int(input("Index:"))
    value = int(input("New Value:"))
    i = index
    myList[index] = value

    print(myList)

    if index == -1:
        break


"""

'''Add items to a list'''

"""
myList = []
item = int(input("How many items:"))

for i in range(1,item + 1):
    item = int(input("Item " + str(i) + ":"))
    myList.append(item)
print(myList)

"""

'''Addition and removal'''
"""
myList = []

while True:
    print(f"The list is now {myList}")
    process = input("a(d)d, (r)emove or e(x)it:").lower()

    if process == "x":
        print("Bye!")
        break
    elif process == "d":
        value = len(myList) + 1
        myList.append(value)
    elif process=="r":
        if len(myList) > 0:
            myList.pop()
    print(myList)

"""

"""
'''Same word twice'''
words = []

while True:
    word = input("Word:").lower()

    if word in words:
        break
    words.append(word)

print(f"You typed in {len(words)} different words")

"""

'''List twice'''




















