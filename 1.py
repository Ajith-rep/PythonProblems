# 1
# n1 = int(input("Enter first number: "))
# n2 = int(input("Enter second number: "))
# print("Multiplication: ",n1*n2)
# print("Addition: ", n1+n2)


# 2
# for i in range(1,11):
#     currentNumber = i
#     prevNumber = i-1
#     sum = currentNumber + prevNumber
#     print(f"Current Number: {currentNumber},Previous Number: {prevNumber}, Sum: {sum}")

# 3
# word = input("Enter a string: ")
# print("Org: ", word)
# size = len(word)
# for i in range(0, size - 1, 2):
#     print(word[i], end=" ")

# 4
# list1 = [10,20,30,40,10]
# list2 = [75,20,44,12,90]
# count = 0
# for i in list1:
#     count +=1
# for i in range(count):
#     if list1[i] == list1[count-1]:
#         print(True)

# #4.1
# def first_last_same(numberList):
#     print("Given List: ",numberList)
#     first_num = numberList[0]
#     last_num = numberList[-1]

#     if(first_num == last_num):
#         return True
#     else:
#         return False

# list1 = [10,20,30,40,10]
# print("Result is: ",first_last_same(list1))

# 5
# list1 = [10,22,30,46,55]
# for i in list1:
#     if(i%5==0):
#         print(i)

# 6
# def count_emma(statement):
#     print("Given string: ",statement)
#     count = 0
#     for i in range(len(statement) - 1):
#         count += statement[i : i+4] == 'Emma'
#     return count

# count = count_emma("Emma is a good developer. Emma is a writer")
# print("Emma appeared ",count," times")

# 7
# for i in range(1,6):
#     for j in range(0,i):
#         print(i,end=" ")
#     print()

# 8
# def isPalindrome(x):
#     orgNum = x
#     revNum = 0
#     while x > 0:
#         rem = x % 10
#         revNum = revNum * 10 + rem
#         x = x // 10
#     if orgNum == revNum:
#         return True
#     else:
#         return False


# print(isPalindrome(1331))


# 9
# def merge_list(list1,list2):
#     list3 = []
#     for i in list1:
#         if(i % 2 == 0):
#             list3 += [i]
#     for j in list2:
#         if(j % 2!=0):
#             list3+=[j]
#     return list3

# x = [2,5,8,10,17]
# y = [1,3,7,20,11]
# print("Result list: ",merge_list(x,y))

# 10
# for i in range(6,0,-1):
#     for j in range(0,i-1):
#         print("*",end=" ")
#     print()

# 11
# def factorial(n):
#     fact = 1
#     if n<=1:
#         return False
#     for i in range(1,n+1):
#         fact*=i
#     print(fact)

# factorial(int(input("Enter a number: ")))


# def prime(n):
#     if n <= 1:
#         return False
#     for i in range(2, n):
#         if n % i == 0:
#             return False
#         else:
#             return True


# print(prime(12))


# perfect
# def perfect(n):
#     sumDiv = 0
#     for i in range(1,n):
#         if(n%i == 0):
#             sumDiv += i
#     if(sumDiv == n):
#         print("Perfect Number")
#     else:
#         print("Not Perfect")

# perfect(7)


# prime list
# def prime(n):
#     list1=[]
#     for i in range(2,n):
#         for j in range(2,i):
#             if i % j ==0:
#                 break
#         else:
#             list1+=[i]
#     print(list1)
# prime(50)


# max , min in a list
# list1 = [5, 6, 3, 7, 8, 12, 4]
# max = 0
# for i in list1:
#     if i > max:
#         max = i
# print(max)
# min = list1[0]  # or min = max
# for i in list1:
#     if min > i:
#         min = i
# print(min)


# sum of a list
# add = [6,3,7,-2,45,43,-34]
# sum = 0
# for i in add:
#     sum += i 
# print(sum)
