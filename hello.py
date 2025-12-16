import sys;

print("Hello world");
print(sys.version);

#--------------------------------------------- variable -------------------------------------------
x = 20
my_variable = "Hii, I am Bhola"
print("Here x is a variable ",x)
print(my_variable)

# How to know the type of any variable
print("Type of x variable is:",type(x))
print("Type of my_variable is:",type(my_variable))

# Assign Multiple Values
a,b,c="Orange","Banana","Charry"
print(a,b,c)

# One Value to Multiple Variables
d=e=f="Apple"
print(d,e,f)

# Global Variable
i=20
def my_func():
    k=30
    print(i)

my_func();
# print(k) -----------------------> Here it is showing error because the k variable is defined inside the my_func() function so we can't access that.

# global keyword
def my_func_2():
    global j
    j=45

my_func_2()
print(j) #-----------------------> Here it is not showing error because the j variable is defined inside the my_func() function but i am make it global by using global keyword.

#-------------------------------------------- DataType-----------------------------------
p="Bhola" # string(str)
q=-12000 # integer(int)
r=3.98 # float
t=4j #complex


z= "98"
h = int(z)
print(h," " ,type(h))








# -------------------------------------- List -----------------------------------------------
# list is used for store multiple value in a single variable
# list item is ordered and changeable.

boys = ["Jon","holly","mike","will","dustin"]
print(type(boys))

# Get the length of the list len()
print(len(boys))

# creating list by using list() constructor
the_list = list(("apple", "banana", "cherry", "orange", "kiwi", "melon", "mango"))
print(type(the_list))
print(len(the_list))

# Access the list items
print(boys[0])
print(the_list[-1])
print(the_list[0])
print(boys[-2])
