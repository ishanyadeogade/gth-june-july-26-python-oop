
# function overloading  : using varialbe length argument 

def add(*a):
    result=0
    for val in a:
        result+=val
    print(result)

add(10,20)
add(10,20,30)
add(10,20,30,40.40)

"""

30
60
100.4

"""