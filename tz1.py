def catching_fibonacci(n):
    cache = dict()
    def fibonacci(n):
        if n in cache:
            return cache[n]
        if n == 0:
            return 0
        if n == 1:
            return 1
        result = fibonacci(n - 1) + fibonacci(n - 2)
        cache[n] = result
        return result
    return fibonacci(n)
fib = catching_fibonacci
print(fib(10))
print(fib(15))
