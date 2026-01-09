import time

def timer(func):
    def wrapper(*args,**kwargs):
        start = time.time()
        print(f"Start time: {start}")
        result = func(*args,**kwargs)
        end = time.time()
        print(f"End time: {end}")
        print(f"{func.__name__} takes time : {end-start}")
        return result
    return wrapper


@timer
def example(n):
    time.sleep(n)
    print("~~~Example~~~")

example(3)