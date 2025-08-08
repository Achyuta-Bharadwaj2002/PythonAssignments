import math
#EXCESRCISE: Function Assignment


#2.12.1. Exercises ➞ Level 1

#Area of a circle is calculated as follows:
#area = π x r x r and perimeter = 2 x π x r.
#Write a function that calculates area_of_circle and perimeter_of_circle.

def circle_specs(radius:float)->tuple[float,float]:
    pi = math.pi
    area = round(pi * (radius ** 2),4)
    perimeter = round(2 * pi * radius,4)
    return area, perimeter

circle_radius = 3
area,perimeter = circle_specs(circle_radius)
print("___________________________________________")
print("The area of the circle:",area)
print("The perimeter of the circle:",perimeter)
print("___________________________________________")

#Write a function called add_all_nums which takes arbitrary number of arguments
#and sums all the arguments. Check if all the list items are number types.
#If not do give a reasonable feedback.

def add_all_nums(*args:float)->float:
    sum = 0
    for i in args:
        if isinstance(i, (int, float)):
            continue
        else:
            return "All arguments must be numbers."
        sum += i
    return sum

print("___________________________________________")
print("The sum of the numbers is:", add_all_nums(1, 2, 3, 4.5, 5.5))
print("___________________________________________")

#Temperature in °C can be converted to °F using this formula: °F = (°C x 9/5) + 32.
#Write a function which converts °C to °F, convert_celsius_2_fahrenheit

def convert_celsius_2_farenheit(temp_celsius:float)->float:
    if not isinstance(temp_celsius, (int, float)):
        return "Give a valid temp in int or float"
    
    temp_farenheit = (temp_celsius * (9/5)) + 32
    return temp_farenheit

temp_c = -40
temp_f = convert_celsius_2_farenheit(temp_c)
print("___________________________________________")
print(f"{temp_c}C is equal to {temp_f}F")
print("___________________________________________")

#Write a function called check_season,
#it takes a month parameter and returns the season:
#Autumn, Winter, Spring or Summer

def check_season(month:int)->str:
    if not isinstance(month, int) or month < 1 or month > 12:
        return "Give a valid month in int between 1 and 12"
    
    if month in [1,2,3]:
        return "Autumn"
    elif month in [4,5,6]:
        return "Summner"
    elif month in [7,8,9]:
        return "Spring"
    elif month in [10,11,12]:
        return "Winter"
    
month = 4
season = check_season(month)

print("___________________________________________")
print(f"Month: {month} is in season: {season}")
print("___________________________________________")  

#calculate the slope of the linear equation 
#i am taking x1 x2 and y1 and y2 as the parameters to the function to calculate the slope.

def calculate_slope(x1:float, y1:float, x2:float, y2:float)->float:
    if x2 - x1 == 0:
        return "cannot devide by zero, x2 and x1 cannot be equal"
    slope = (y2 - y1) / (x2 - x1)
    return slope

x1, y1 = 2, 3
x2, y2 = 4, 7

slope = calculate_slope(x1, y1, x2, y2)
print("___________________________________________")
print(f"The slope of the line between points ({x1}, {y1}) and ({x2}, {y2}) is: {slope}")
print("___________________________________________")

#Quadratic equation solver: ax^2 + bx + c = 0
def solve_quadratic_eqn(a:float, b:float, c:float)->tuple:
    discriminant = b**2 - 4*a*c
    if discriminant < 0:
        return "No real solutions"
    elif discriminant == 0:
        x = -b / (2*a)
        return (x,)
    else:
        x1 = (-b + math.sqrt(discriminant)) / (2*a)
        x2 = (-b - math.sqrt(discriminant)) / (2*a)
        return (x1, x2)

print("___________________________________________")
print("Quadratic solutions for 1x2 + -3x + 2 = 0:", solve_quadratic_eqn(1, -3, 2))
print("___________________________________________")

#Print each element of a list
def print_list(lst:list)->None:
    for item in lst:
        print(item)

print("___________________________________________")
print_list(['apple', 'banana', 'cherry'])
print("___________________________________________")

#Reverse a list using a loop
def reverse_list(arr:list)->list:
    reversed_arr = []
    for i in range(len(arr)-1, -1, -1):
        reversed_arr.append(arr[i])
    return reversed_arr

print("___________________________________________")
print(reverse_list([1, 2, 3, 4, 5]))
print(reverse_list(["A", "B", "C"]))
print("___________________________________________")

#Capitalize list items
def capitalize_list_items(lst:list)->list:
    capitalized = []
    for item in lst:
        if isinstance(item, str):
            capitalized.append(item.capitalize())
        else:
            capitalized.append(item)
    return capitalized

print("___________________________________________")
print(capitalize_list_items(['apple', 'banana', 'cherry']))
print("___________________________________________")

#Add item to list
def add_item(lst:list, item)->list:
    lst.append(item)
    return lst

food_staff = ['Potato', 'Tomato', 'Mango', 'Milk']
numbers = [2, 3, 7, 9]
print("___________________________________________")
print(add_item(food_staff, 'Rice'))
print(add_item(numbers, 5))
print("___________________________________________")

#Remove item from list
def remove_item(lst:list, item)->list:
    if item in lst:
        lst.remove(item)
    return lst

food_staff2 = ['Potato', 'Tomato', 'Mango', 'Milk']
numbers2 = [2, 3, 7, 9]
print("___________________________________________")
print(remove_item(food_staff2, 'Mango'))
print(remove_item(numbers2, 3))
print("___________________________________________")

#Sum of numbers in range 1 to n
def sum_of_numbers(n:int)->int:
    total = 0
    for i in range(1, n+1):
        total += i
    return total

print("___________________________________________")
print(sum_of_numbers(5))
print(sum_of_numbers(10))
print(sum_of_numbers(100))
print("___________________________________________")

#Sum of odd numbers in range 1 to n
def sum_of_odds(n:int)->int:
    total = 0
    for i in range(1, n+1):
        if i % 2 != 0:
            total += i
    return total

print("___________________________________________")
print(sum_of_odds(10))
print("___________________________________________")

#Sum of even numbers in range 1 to n
def sum_of_even(n:int)->int:
    total = 0
    for i in range(1, n+1):
        if i % 2 == 0:
            total += i
    return total

print("___________________________________________")
print(sum_of_even(10))
print("___________________________________________")


#2.12.2. Exercises ➞ Level 2
#Declare a function named evens_and_odds.
#It takes a positive integer as parameter and it counts number of evens and odds in the number.

def evens_and_odds(num:int)->tuple:
    string_num = str(num)
    even_count = 0
    odd_count = 0 
    for i in string_num:
        if int(i)%2 == 0:
            even_count +=1
        else:
            odd_count +=1

    return even_count, odd_count        

even,odd = evens_and_odds(1234567)
print("___________________________________")
print(f"even numbers count in number '1234567' is {even}")
print(f"odd number count in the number '1234567' is {odd}")
print("___________________________________")


#Write a function that takes in a whole number and gives the factorial of the number 

def factorial(number:int)->int:
    if not isinstance(number ,int):
        return "Enter a valid interger number no decimals"
    
    final = 1
    for i in range(1,number+1):
        final = final*i
    
    return final

print("___________________________________")
print("The factorial of number 7 is :",factorial(7))
print("___________________________________")


#write a function to see if the value given is empty or not 
def is_empty(value) -> bool:
    return not bool(value)

print("___________________________________")

#Calculate mean of a list
def calculate_mean(lst:list)->float:
    if len(lst) == 0:
        return "List is empty"
    return sum(lst) / len(lst)

#Calculate median of a list
def calculate_median(lst:list)->float:
    n = len(lst)
    if n == 0:
        return "List is empty"
    sorted_lst = sorted(lst)
    mid = n // 2
    if n % 2 == 0:
        return (sorted_lst[mid - 1] + sorted_lst[mid]) / 2
    else:
        return sorted_lst[mid]

#Calculate mode of a list
def calculate_mode(lst:list):
    if len(lst) == 0:
        return "List is empty"
    count_dict = {}
    for item in lst:
        count_dict[item] = count_dict.get(item, 0) + 1
    max_count = max(count_dict.values())
    modes = [k for k, v in count_dict.items() if v == max_count]
    if len(modes) == 1:
        return modes[0]
    else:
        return modes  # If multiple modes

#Calculate range of a list
def calculate_range(lst:list)->float:
    if len(lst) == 0:
        return "List is empty"
    return max(lst) - min(lst)

#Calculate variance of a list
def calculate_variance(lst:list)->float:
    n = len(lst)
    if n == 0:
        return "List is empty"
    mean = calculate_mean(lst)
    total = 0
    for x in lst:
        total += (x - mean) ** 2
    return total / n

#Calculate standard deviation of a list
def calculate_std(lst:list)->float:
    variance = calculate_variance(lst)
    if isinstance(variance, str):
        return variance
    return variance ** 0.5

sample_list = [1, 2, 2, 3, 4, 5, 5, 5]
print("___________________________________")
print("Mean:", calculate_mean(sample_list))
print("Median:", calculate_median(sample_list))
print("Mode:", calculate_mode(sample_list))
print("Range:", calculate_range(sample_list))
print("Variance:", calculate_variance(sample_list))
print("Standard Deviation:", calculate_std(sample_list))
print("___________________________________")

#Check if a number is prime
def is_prime(num:int)->bool:
    if num <= 1:
        return False
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            return False
    return True

print("___________________________________")
print("Is 7 prime?", is_prime(7))
print("Is 10 prime?", is_prime(10))
print("___________________________________")

#Check if all items are unique in the list
def all_unique(lst:list)->bool:
    return len(lst) == len(set(lst))

print("___________________________________")
print("All unique in [1,2,3,4]:", all_unique([1,2,3,4]))
print("All unique in [1,2,2,4]:", all_unique([1,2,2,4]))
print("___________________________________")

#Check if all items are of the same data type
def same_type(lst:list)->bool:
    if len(lst) == 0:
        return True
    first_type = type(lst[0])
    for item in lst:
        if type(item) != first_type:
            return False
    return True

print("___________________________________")
print("Same type in [1,2,3]:", same_type([1,2,3]))
print("Same type in [1,'a',3]:", same_type([1,'a',3]))
print("___________________________________")

#Check if provided variable name is a valid Python variable
def is_valid_variable(var:str)->bool:
    if not isinstance(var, str):
        return False
    if not var.isidentifier():
        return False
    return True

print("___________________________________")
print("Is 'my_var' a valid variable?", is_valid_variable('my_var'))
print("Is '2abc' a valid variable?", is_valid_variable('2abc'))
print("___________________________________")


