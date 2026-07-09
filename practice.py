# num=int(input("Enter a num: "))
# if(num%2==0):
#     print("Its a even num")
# else:
#     print('odd num')

#####
# dict=[]
# mov=input("Enter a value:")
# dict.append(mov)
# mov=input("Enter a value:")
# dict.append(mov)
# mov=input("Enter a value:")
# dict.append(mov)
# print(dict)

#####
# list1=[1,2,3,2]
# list2=list1.copy()
# list2.reverse()
# if(list2==list1):
#     print("palindome")
# else:
#     print("not palindome")

####
##takking input in the dictionaries
# n = int(input("How many items? "))
# my_dict = {}

# for _ in range(n):
#     key = input("Enter key: ")
#     value = input("Enter value: ")
#     my_dict[key] = value

# print(my_dict)


###
###find target value
# def has_pair_with_sum(nums, target):
#     seen = set()
#     for num in nums:
#         if target - num in seen:
#             return True
#         seen.add(num)
#     return False

# nums = [2, 7, 11, 15]
# target = 9
# print(has_pair_with_sum(nums, target))
user_input = input("Enter a dictionary: ")
my_dict = eval(user_input)
print(my_dict)