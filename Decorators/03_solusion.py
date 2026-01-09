import time

def cache(func):
    cached_args = {}
    print(f"init cached_args: {cached_args}")
    def wrapper(*args):
        if args in cached_args:
            return cached_args[args]
        result=func(*args)
        cached_args[args] = result
        print(f"cached_args: {cached_args}")
        return result
    return wrapper
    
@cache
def add(a,b):
    time.sleep(4)
    return a+b
    

print(add(3,4))
print(add(3,4))
print(add(2,4))