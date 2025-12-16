# Temperature converter


# 1. Convert Celsius to Fahrenheit
def celsius_to_fahrenheit_fun():
    celsius_value = float(input("Enter the celsius: "))

    # Formula
    fahrenheit_value = float((celsius_value * 1.8) + 32)

    return fahrenheit_value


# 2. Convert Fahrenheit to Celsius
def fahrenheit_to_celsius_fun():
    fahrenheit_value = float(input("Enter the fahrenheit: "))

    # Formula
    celsius_value = float((fahrenheit_value - 32) / 1.8)

    return celsius_value


# 3. Grade Calculator
def grade_calculator():
    user_mark = int(input("Enter the mark: "))

    if user_mark <= 100 and user_mark >= 80:
        print("Grade A")

    elif user_mark < 80 and user_mark >= 60:
        print("Grade B")

    elif user_mark < 60 and user_mark >= 30:
        print("Grade C")

    elif user_mark < 30:
        print("Fail")

    else:
        ("Please enter a valid number")


# 3. List operations
def list_operations():
    list1 = [
        "Mice",
        "Will",
        "Dustin",
        "Lucas",
        "El",
        "Max",
        "Erica",
        "Steve-Harrington",
    ]
    list2 = [100, 200, 300, 400, 600, 700, 800, 900, 1000]

    # append(value)
    list1.append("Vacna")
    list2.append(1100)
    print(list1)
    print(list2)

    # insert(pos,value)
    list1.insert(3, "Jose")
    print(list1)

    # extend(iterable object)
    list1.extend(list2)
    print(list1)

    # remove(item_name)
    list1.remove("Jose")
    print(list1)

    # pop(index_number)
    list2.pop()
    print(list2)

    # clear()
    list2.clear()
    print(list2)

    # del keyword(del list_name)
    del list1[2]
    print(list1)

    # sort()
    # list1.sort()
    # print(list1)


# 4.Dictionary manipulation
def dict_manipulation():
    my_dict = {
        "name": "Bhola",
        "age": 22,
        "company": "QSource",
    }

    # access the dict item
    x = my_dict["age"]
    print(x)

    # get()
    y = my_dict.get("name")
    print(y)

    # modify the dict value.
    my_dict.update({"name": "Bholasankar"})
    print(my_dict)
    my_dict["age"] = 34
    print(my_dict)

    # Add new key value pair
    my_dict.update({"starting_year": "2025"})
    print(my_dict)

    # remove
    my_dict.pop("age")
    print(my_dict)


# 5. Function with *arg
def my_fun(*num):
    print("The sum is: ", num[2] + num[3])


def main():
    # print(celsius_to_fahrenheit_fun())
    # print(fahrenheit_to_celsius_fun())
    # grade_calculator()
    # list_operations()
    # dict_manipulation()
    my_fun(1, 2, 3, 4, 5, 5, 6)


if __name__ == "__main__":
    main()
