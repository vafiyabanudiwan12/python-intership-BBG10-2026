# Task 2: shout decorator - prints output in UPPERCASE
import io
import contextlib

def shout(func):
    def wrapper():
        f = io.StringIO()
        with contextlib.redirect_stdout(f):
            func()
        output = f.getvalue()
        print(output.upper(), end="")
    return wrapper

@shout
def greet():
    print("hello world")

greet()