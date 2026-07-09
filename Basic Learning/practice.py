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
# user_input = input("Enter a dictionary: ")
# my_dict = eval(user_input)
# print(my_dict)

# def two_sum(nums, target):
#     lookup = {}
#     for i, num in enumerate(nums):
#         complement = target - num
#         if complement in lookup:
#             return [lookup[complement], i]
#         lookup[num] = i
#     return None

# # Step 1: Get input from the user
# input_str = input("Enter numbers separated by spaces: ")
# nums = list(map(int, input_str.split()))
# target = 8

# # Step 2: Find indices of the numbers that add up to the target
# result = two_sum(nums, target)

# # Step 3: Display the result
# if result:
#     print(f"Indices of numbers that add up to {target} are: {result}")
#     print(f"Numbers: {nums[result[0]]} + {nums[result[1]]} = {target}")
# else:
#     print(f"No two numbers found that add up to {target}.")

