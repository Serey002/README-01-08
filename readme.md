## 1. Reverse text 

```python
text='Hello Baby'
reverse=''
for i in range(1,len(text)+1):
    reverse+=text[-i]
print(reverse)
```
`OUT: ybaB olleH`
## 2. Reverse last index of text 

```python
text = 'Hello Baby'
lastindex = len(text) - 1
reverse = ''
for i in range(len(text)):
    reverse += text[lastindex - i]
print(reverse)
```
`OUT: ybaB olleH`
## 3. Find index odd number of array 

```python
arr = [5, 7, 8, 4, 3]
indexOfOdd = []
for i in range(len(arr)):
    if arr[i] %2 == 1:
        indexOfOdd.append(i)
print(indexOfOdd)
```
`OUT: [0, 1, 4]`
## 4. Find average of array 

```python
arr = [5, 7, 8, 4, 3]
average = 0
sum = 0
for value in arr:
    sum += value
average = sum / len(arr)
print(average)
```
`OUT: 5.4`
## 5. Display name of array dictionary one by one

```python
arr = [
    {'name': 'bopha', 'age': 18},
    {'name': 'thida', 'age': 12},
    {'name': 'kanha', 'age': 16},
]
for dics in arr:
    print(dics['name'])
```
`OUT: bopha thida kanha`
## 6. Sum number of array

```python
arr = [5, 7, 8, 4, 3]
sum = 0
for value in arr:
    sum += value
print(sum)
```
`OUT: 27`
## 7. Find even number of array one by one

```python
arr = [5, 7, 8, 4, 3]
for value in arr:
    if value % 2 == 0:
        print(value)
```
`OUT: 4`
`     3`
## 8. Find minimux number of array 

```python
arr = [10, 40, 20, 4, 3]
min = arr[0]
for value in arr:
    if value < min:
        min = value
print(min)
```
`OUT: 3`

## 9. Move number  of array one step to the right
```python
arr = [0, 0, 1, 0, 0]
isFound = False
for i in range(len(arr) - 1):
    if arr[i] == 1 and not isFound:
        arr[i] = 0
        arr[i + 1] = 1
        isFound = True
print(arr)
```
`OUT: [0, 0, 0, 1, 0]`
## 10. Move number  of array one step to the left

```python
arr = [0, 0, 1, 0, 0]
isFound = False
for i in range(len(arr) - 1):
    if arr[i] == 1 and not isFound:
        arr[i] = 0
        arr[i - 1] = 1
        isFound = True
print(arr)
```
`OUT: [0, 1, 0, 0, 0]`

## 11. Find minimux number of array 

```python
arr = [10, 40, 20, 4, 3]
max = arr[0]
for value in arr:
    if value > max:
        max = value
print(max)
```
`OUT: 40`

## 12. Sum number in row of array2D

```python
arr2D = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9],
]
sum = 0
arr = []
for row in range(len(arr2D)):
    for col in range(len(arr2D[row])):
        sum += arr2D[row][col]
    arr.append(sum)
    sum = 0
print(arr)
```
`OUT: [6, 15, 24]`