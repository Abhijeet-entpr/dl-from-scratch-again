def make_list(x, list = []):
    list.append(x)
    print(list)

def fixed_default_value(x, list = None):
    if list is None:
        list = []
    list.append(x)
    print(list)

# make_list("2")
# make_list("3")
# make_list("4")

# fixed_default_value(1)
# fixed_default_value(2)
# fixed_default_value(3)


def coffe_shop(sugar, *types, **brands):
    print(f"my answer is {sugar} for adding sugar")
    for t in types:
        print(t)
    print("-" * 40)
    for rating in brands:
        print(rating, "," , brands[rating])


# coffe_shop("yes", "how are you ?", "Would you like to try expresso or latte?", 
# shop="starbucks", shop2="cafe_coffe_day", Brand="Bru", Brand2="Nestle")


# Closures

def functionA(name):
   name ="New name"
   def functionB():
      print (name)
   return functionB
   
myfunction = functionA("My name")
myfunction()

# fix using nonlocal keyword.



# Python protects outer variables from accidental overwriting by assuming any variable assigned inside a function is strictly local to that function.

# 1. Python's Safety Design

# In Python, you don't use keywords like let, var, or int to declare variables—you just write x = 10.
# • If inner functions could automatically edit outer variables, using a common variable name like count or i inside functionB would silently overwrite functionA's variables and cause hard-to-find bugs.
# • To prevent this, Python enforces a rule: reading outer variables is allowed automatically, but modifying (rebinding) them requires explicit permission (nonlocal or global).

# 2. Compile-Time Scope Checking

# Before functionB even runs a single line of code, Python scans the entire function body to determine which variables are local:
# • Python sees counter += 1 (which is counter = counter + 1).
# • Because there is an = sign assigning to counter, Python flags counter as a local variable for the entire functionB.
# • When functionB actually runs, Python ignores functionA's counter completely and looks only inside functionB's empty local memory—leading to the crash.

# 3. Immutability of Integers

# In your code, counter = 0 is an integer, and integers are immutable (cannot be changed in place) in Python:
# • Running counter += 1 doesn't change the number 0 into 1; it creates a brand-new 1 object and tries to re-point the variable name counter to it.
# • Re-pointing a variable name is an assignment, which triggers Python's local-variable rule. (Interestingly, if counter were a mutable list like counter = [0], functionB could run counter[0] += 1 without nonlocal, because modifying an item inside a list doesn't reassign the variable name itself.)
# Would you like to see:
# • How mutable objects (like a list or dictionary) bypass the need for nonlocal
# • How LEGB scope rules decide where Python looks for variables
# Let me know which concept would be most helpful to break down next.


def counter():
    count = 0
    def increase_counter():
        nonlocal count
        count += 1
        print(count)
    return increase_counter  # No parentheses () here!

# Create the closure once (initializes count = 0 once)
my_counter = counter()

# Call the returned inner function multiple times
# my_counter()  # Prints 1
# my_counter()  # Prints 2
# my_counter()  # Prints 3

from functools import wraps
import time
def time_it(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start_time = time.perf_counter()
        result = func(*args, **kwargs)
        end_time = time.perf_counter()
        elapsed_time = end_time - start_time
        print(f"Function '{func.__name__}' executed in {elapsed_time:.6f} seconds")
        return result
    return wrapper

@time_it
def func_test():
    total = 0
    for i in range(1000000):
        total += i
    return total

result = func_test()