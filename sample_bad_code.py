import os

def add_item(item, items=[]):
    items.append(item)
    return items

def check_value(value):
    if value == None:
        return "empty"
    elif value == None:
        return "also empty"
    return "ok"

def divide(a, b):
    try:
        return a / b
    except:
        return 0

password = "admin123"
print(check_value(None))