# text = 'Hello Baby'
# lastindex = len(text) - 1
# reverse = ''
# for i in range(len(text)):
#     reverse += text[lastindex - i]
# print(reverse)

# arr = [5, 7, 8, 4, 3]
# for value in arr:
#     if value % 2 == 0:
#         print(value)

# arr = [
#     {'name': 'bopha', 'age': 18},
#     {'name': 'thida', 'age': 12},
#     {'name': 'kanha', 'age': 16},
# ]
# for dics in arr:
#     print(dics['name'])

# arr = [0, 0, 1, 0, 0]
# isFound = False
# for i in range(len(arr) - 1):
#     if arr[i] == 1 and not isFound:
#         arr[i] = 0
#         arr[i - 1] = 1
#         isFound = True
# print(arr)

# arr = [10, 40, 20, 4, 3]
# max = arr[0]
# for value in arr:
#     if value > max:
#         max = value
# print(max)

# arr2D = [
#     [1, 2, 3],
#     [4, 5, 6],
#     [7, 8, 9],
# ]
# sum = 0
# arr = []
# for row in range(len(arr2D)):
#     for col in range(len(arr2D[row])):
#         sum += arr2D[row][col]
#     arr.append(sum)
#     sum = 0
# print(arr)
# arr = [5, 7, 8, 4, 3]
# sum = 0
# for value in arr:
#     sum += value
# print(sum)

# arr = [5, 7, 8, 4, 3]
# average = 0
# sum = 0
# for value in arr:
#     sum += value
# average = sum / len(arr)
# print(average)

# arr = [5, 7, 8, 4, 3]
# indexOfOdd = []
# for i in range(len(arr)):
#     if arr[i] %2 == 1:
#         indexOfOdd.append(i)
# print(indexOfOdd)

text = 'Hello Baby'
lastindex = len(text) - 1
reverse = ''
for i in range(len(text)):
    reverse += text[lastindex - i]
print(reverse)