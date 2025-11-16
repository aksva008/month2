from datetime import datetime as dt

def checkout(func):
    def wrapper(*args, **kwargs):
        print("Время срабатывания", dt.now())
        result = func(*args, **kwargs)
        print("конец")
        return result
    return wrapper

@checkout
def hello():
    print("привет")

hello()