from datetime import datetime

def date_time(func):
    def wrapper(*args, **kwargs):
        print("date_time: start")
        result = func(*args, **kwargs)
        print("date_time: end")
        return result
    return wrapper