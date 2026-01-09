def main_decorator(func):
    print(f"Entered into Main Decorator Function...")
    def details_func(*args,**kwargs):
        print(f"Entered into Inner Decorator Function...")
        func(*args,**kwargs)
        print(f"Function name: {func.__name__}")
        print(f"Arguments are: {args,kwargs}")
    return details_func


@main_decorator
def func1(*args,**kwargs):
    total = 0
    for n in args:
        total +=n
    print(f"Result: {total}")

func1(1,2,3,5)