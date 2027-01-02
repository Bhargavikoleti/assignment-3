# Creating a dict
course = {
    "Python": 10,
    "Java": 8,
    "C Programming": 5,
    "Data Structures": 12,
    "Web Development": 7
}
# Function to add a book
def add_book(title, count):
    if title in course:
        course[title] = course[title] + count
    else:
        course[title] = count
# Function to remove a book
def remove_book(title, count):
    if title in course:
        course[title] = course[title] - count
        if course[title] <= 0:
            del course[title]
# Function to check stock
def check_stock(title):
    if title in course:
        return course[title]
    else:
        return 0
# sorted function
def list_inventory():
    return sorted(course.items())
# functions
add_book("Python", 5)
add_book("Machine Learning", 6)
add_book("AI", 4)
remove_book("Java", 3)
remove_book("C Programming", 5)
print("Python stock:", check_stock("Python"))
print("Java stock:", check_stock("Java"))
print("SQL stock:", check_stock("SQL"))
print("\nComplete course:")
for title, count in list_inventory():
    print(title, ":", count)
