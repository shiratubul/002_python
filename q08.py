import sys
from q07 import Person

people = []

if len(sys.argv) < 2:
    print("Usage: python q08.py <filename>")
    sys.exit(-1)

filename = sys.argv[1]  

with open(filename, "r") as f:
    for line in f:
        parts = line.strip().split()
        if len(parts) >= 2:
            first, last = parts[0], parts[1]
            people.append(Person(first, last))
        else:
            print("invalid")

print("people: ")
for p in people:
    print(p.first, p.last)


def sort_people(people, type="first"):
    if type not in ("first", "last"):
        raise ValueError("type must be 'first' or 'last'")
    return sorted(people, key=lambda p: getattr(p, type)) 

sort=sort_people(people,"last")
print("sort: ")
for p in sort:
    print(p.first, p.last)