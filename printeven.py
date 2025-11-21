#Write a program to print all even numbers from a given list in the given order until you reach number 237 or end of the list.

nums = input("Enter numbers: ").split()

for x in nums:
    num = int(x)
    if num == 237:
        break
    if num % 2 == 0:
        print(num)

