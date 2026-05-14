'''LINE'''
def line(num:int,chr:str):
      if chr == "":
          character = "*"
      else:
          character = chr[0]

      print(num * character)

line(7, "%")
line(10, "LOL")
line(3, "")

print("-------------------------------------")

'''A BOX OF HASHES'''

def box_of_hashes(num : int):
   for i in range(num):
       rs = 10 * "#"
       print(rs)

box_of_hashes(5)
print()
box_of_hashes(2)

print("-------------------------------------")

'''A SQUARE OF HASHES'''

def square_of_hashes(num:int):
    for i in range(num):
        res = num * "#"
        print(res)

square_of_hashes(5)
print()
square_of_hashes(3)

print("-------------------------------------")

'''A SQUARE'''

def square(num:int,ch:str):
    for i in range(num):
        res = num * ch
        print(res)

square(5, "*")
print()
square(3, "o")


print("-------------------------------------")

'''A TRIANGLE'''

def triangle(num:int):
    for i in range(num + 1):
        res = i * "#"
        print(res)

triangle(6)
print()
triangle(3)


print("-------------------------------------")

'''A SHAPE'''

def shape(num1:int, ch1:str,num2:int,ch2:str):
    for i in range(num1 + 1):
        res = i * ch1
        print(res)
    for j in range(num2):
        res2 = num1 * ch2
        print(res2)


shape(5, "X", 3, "*")
print()
shape(2, "o", 4, "+")
print()
shape(3, ".", 0, ",")

print("-------------------------------------")

'''A SPRUCE'''

def spruce(n: int):
    for i in range(1,n + 1):
        bosluk = " " * (n - i)

        yildiz = "*" * (2 * i - 1)

        print(bosluk + yildiz)
        yildiz += "**"

    print(" " * (n - 1) + "*")

spruce(3)
print()
spruce(5)

print("-------------------------------------")

'''THE GREATEST NUMBER'''

def greatest_number(num1:int,num2:int,num3:int):
    if num1 > num2 and num1 > num3:
        return num1
    elif num2 > num1 and num2 > num3:
        return num2
    elif num3 > num1 and num3 > num2:
        return num3
    else:
        return 0
print(greatest_number(3, 4, 1)) # 4
print(greatest_number(99, -4, 7)) # 99
print(greatest_number(0, 0, 0)) #0

print("-------------------------------------")

'''SAME CHARACTERS'''

def same_chars(char:str,index1:int,index2:int):
    if index1 < 0 or index2 < 0 or index1 >= len(char) or index2 >= len(char):
        return False

    if char[index1] == char[index2]:
        return True

    else:
        return False
# same characters m and m
print(same_chars("programmer", 6, 7)) # True

# different characters p and r
print(same_chars("programmer", 0, 4)) # False

# the second index is not within the string
print(same_chars("programmer", 0, 12)) # False

print("-------------------------------------")

'''FIRST, SECOND AND LAST WORDS'''

sentence = "it was a dark and stormy python"
def first_word(sentence:str):
    for i in range(1,len(sentence) + 1):
        if sentence[i] == " ":
            return sentence[:i]
    return sentence
print(first_word(sentence))

def second_word(sentence:str):
   if len(sentence.split()) >= 2:
        return sentence.split()[1]

print(second_word(sentence))

def last_word(sentence:str):
    lastw = sentence.split()
    if len(lastw) >= 1:
        return lastw[-1]

print(last_word(sentence))