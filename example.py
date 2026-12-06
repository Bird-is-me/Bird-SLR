import bird_slr
from bird_slr import inputx, slr, time

name = "Bird"
count = 3
print(name)
for _bird_index in range(int(count)):
    print("Hello")
if count > 1:
    print("Ready")
else:
    print("Waiting")
def greet(person):
    return "Hello " + person
print(greet(name))
