
def table_operation(list1, list2, operator):
    table = [[" "] + list1]  
    table += [[b] + [operator(a, b) for a in list1] for b in list2]
    return table

def print_table(table):
    max_width = max(len(str(item)) for row in table for item in row)
    for row in table:
        print(" | ".join(f"{str(item):>{max_width}}" for item in row))

def add(x,y):
    return x+y;

list1 = [1, 2, 3, 4]
list2 = [5, 6, 7]

add_table = table_operation(list1, list2, add)
print("add_table:")
print_table(add_table)

