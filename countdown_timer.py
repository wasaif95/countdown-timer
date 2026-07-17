import time 

number = int(input("Enter a number:"))

while number >= 0:
    print(number)
    time.sleep(1)
    number -= 1

print("Time's up!")