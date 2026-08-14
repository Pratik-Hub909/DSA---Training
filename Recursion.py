def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)


n = int(input("Enter a number: "))
print("Factorial:", factorial(n))


def fibonacci(n):
    if n == 0:
        return 0
    if n == 1:
        return 1
    return fibonacci(n - 1) + fibonacci(n - 2)

n = int(input("Enter the position: "))
print("Fibonacci:", fibonacci(n))


def is_palindrome(s):
    if len(s) <= 1:
        return True

    if s[0] != s[-1]:
        return False

    return is_palindrome(s[1:-1])

s = input("Enter a string: ")

if is_palindrome(s):
    print("Palindrome")
else:
    print("Not a Palindrome")
    
    
def reverse_string(s):
    if len(s) <= 1:
        return s

    return reverse_string(s[1:]) + s[0]

s = input("Enter a string: ")
print("Reversed string:", reverse_string(s))    
 
    
def capitalize_first(arr):
    if len(arr) == 0:
        return []

    return [arr[0][0].upper() + arr[0][1:]] + capitalize_first(arr[1:])

arr = ["hello", "world", "python", "recursion"]

print(capitalize_first(arr))    
    
    