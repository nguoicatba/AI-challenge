import time



def hello(func):
    print("Hello World")
    def wrapper(*args,**kwargs):
        result = func(*args,**kwargs)
        if (type(result) == int):
            print(result * 2)
        elif (type(result) == str):
            print("Hello "+ result)
        return result
    return wrapper

@hello
def cong(a,b):
    return a+b

print(cong(1,2))
print(cong("Nguyen ","Kien"))        
        
