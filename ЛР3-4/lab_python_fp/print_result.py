def print_result(func):
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        print(func.__name__)
        if isinstance(result, list):
            for x in result:
                print(x)
        elif isinstance(result, dict):
            for k, v in result.items():
                print(f'{k} = {v}')
        else:
            print(result)
        return result
    return wrapper

@print_result
def f1():
    return {1: 2, 2:3}

f1()