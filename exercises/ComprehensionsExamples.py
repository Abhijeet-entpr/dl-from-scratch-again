
squares = []
for i in range(1, 6):
    squares.append(i ** 2)
print(squares)

squares2 = [x**2 for x in range(1, 6)]

print(f'{squares2} Squares Using comprehensions')
# ---------------------------------------------
evens = []

for i in range(1, 21):
    if i % 2 == 0:
        evens.append(i)

print(evens)

even2 = [x for x in range(1, 21) if x%2==0]
print(f'{even2} Evens using comp')
# ---------------------------------------------

words = ["hello", "python", "world", "coding"]
uppercase = []

for word in words:
    uppercase.append(word.upper())
print(uppercase)

uppercase2 = [word.upper() for word in words]
print(f"{uppercase2} Uppercase in comp")

# ---------------------------------------------

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
result = []

for num in numbers:
    if num % 2 == 0:
        result.append(num ** 2)

print(result)

result2 = [num**2 for num in numbers if num%2==0]
print(f'{result2} Numbers using comp')


#----------------------------------------------

scores = {"Alice": 85, "Bob": 62, "Charlie": 91, "Diana": 58}
passing = {}
for name, score in scores.items():
    if score >= 70:
        passing[name] = score

{key: val for key, val in scores.items() if val >= 70}

print("------------------------------")
######## Batch Generator

def batch_generator(data, n):
    for i in range(0, len(data), n):
        yield data[i : i + n]

items = list(range(23))
for batch in batch_generator(items, 5):
    print(batch)


##### Compare sys.getsizeof: list comprehension vs generator over 1M items


import sys

# 1. List Comprehension (uses square brackets)
list_comp = [x for x in range(1_000_000)]

# 2. Generator Expression (uses parentheses)
gen_exp = (x for x in range(1_000_000))   

print("List size:", sys.getsizeof(list_comp), "bytes")
print("Generator size:", sys.getsizeof(gen_exp), "bytes")