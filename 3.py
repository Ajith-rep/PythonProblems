# sum of digits in a number:
# def sum(num):
#     sum = 0
#     while num > 0:
#         digit = num % 10
#         num = num//10
#         sum += digit
#     return sum
# print(sum(123))

# reverse of the number:
# def reverse(num):
#     rev = 0
#     while num>0:
#         digit = num % 10
#         rev = rev * 10 + digit
#         num = num//10
#     return rev
# print(reverse(123))

# factorial of a number:
# def factorial(n):
#     fact = 1
#     for i in range(1,n+1):
#         fact*=i
#     print(f"Factorial of {n}: {fact}")
# factorial(6)

# print middle characters of given string or number:
# str1 = input("Enter a string or number: ")
# list1 = []
# count = 0
# for i in str1:
#     list1+=i
#     count+=1
# list2 = ""
# for i in range(1,count-1):
#     if(list1 is int):
#         list2 += int(list1[i])
#     else:
#         list2 += list1[i]
# print(list2, end="")

# check whether sum of digits except first and last is equal to first and last digit
# num = "75547"
# first = int(num[0])
# last = int(num[-1])
# mid_sum = 0

# for i in range(1, len(num) - 1):
#     mid_sum += int(num[i])

# if mid_sum == (first + last):
#     print("Equal")
# else:
#     print("Not Equal")

#prg to check whether digits in-between the first and last are less than first and last
num = '8749'
first = int(num[0])
last = int(num[-1])
flag = True
for i in range(1, len(num) - 1):
    mid = int(num[i])
    if not (mid < first and mid < last):
        flag = False
        break
if flag:
    print("True")
else:
    print("False")
