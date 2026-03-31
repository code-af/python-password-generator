#!/usr/bin/python3
import random
import sys

letters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&()[]{};'_:,./<>?+-*`~"
password = ""

arg = len(sys.argv)
size = int(sys.argv[arg-1])
while len(password) < size < 90:
    letter = random.choice(letters)
    if letter not in password:
        password += letter
print("suggested password -> ", password)