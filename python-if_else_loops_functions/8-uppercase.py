#!/usr/bin/python3
def uppercase(str1):
    for i in str1:
        if ord(i) <= 122 and ord(i) >= 97:
            print("{}".format(chr(ord(i) - 32)), end="")
        else:
            print("{}".format(i), end="")
