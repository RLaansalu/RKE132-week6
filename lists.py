

import random

# len()
""" print(f"we have {len(shopping_list)} items in our shopping list") """

# append()
""" shopping_list.append(["flour", "sugar", "baking powder"]) """

# extned()

""" shopping_list.extend(["flour", "sugar", "baking powder"]) """

# remove()
""" shopping_list.remove("cheese") """

""" for item in shopping_list.copy():
    if item == "cheese":
        shopping_list.remove(item) """


# count

""" n= shopping_list.count("cheese")

print(f"there are {n} cheese in our shopping list") """

# index()

""" appels_index = shopping_list.index("appels")

shopping_list[appels_index] = "bananas"  """


# itme in
""" found= "milk" in shopping_list """


""" for item in shopping_list:
    if item == "soya milk":
        found = True
        break """

""" if found:
    print("we have milk in our shopping list")
else:
    print("we don't have milk in our shopping list") """


# sort()

""" print(shopping_list)


shopping_list.sort(reverse=True)
print(shopping_list) """


# reverse()
shopping_list = ["cheese","appels", "bread", "cheese", "milk", "eggs","cheese"]

""" print(shopping_list)

shopping_list.reverse()

print(shopping_list) """


# random

random_item= random.choice(shopping_list)
print(random_item)

""" # for item in shopping_list:
#     print(item)
 """

