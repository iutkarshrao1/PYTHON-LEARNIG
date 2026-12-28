# Creating a decorator

def my_decorator(function):

    def wrapper():
        print("Before function execution")

        function()

        print("After function execution")

    return wrapper


@my_decorator
def greet():
    print("Hello! Welcome to Python.")


# Calling decorated function
greet()