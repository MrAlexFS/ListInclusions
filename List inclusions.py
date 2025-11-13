squares = [x**2 for x in range(1, 11)]
print(squares)



evens = [x for x in range(1, 21) if x % 2 == 0]
print(evens)



words = ["python", "java", "c++"]
upper_words = [word.upper() for word in words]
print(upper_words)



words = ["яблоко", "банан", "апельсин", "груша"]
lengths = [len(word) for word in words]
print(lengths)



doubled = [x * 2 for x in range(1, 16)]
print(doubled)



numbers = [-5, 3, -2, 8, -1, 10, 0]
positives = [x for x in numbers if x > 0]
print(positives)



names = ["Alice", "Bob", "Charlie"]
formatted = [f"Имя: {name}" for name in names]
print(formatted)



multiples_of_3 = [x for x in range(1, 31) if x % 3 == 0]
print(multiples_of_3)



numbers = [10, 20, 30, 40, 50]
str_numbers = [str(x) for x in numbers]
print(str_numbers)



letters = ['a', 'b', 'c']
numbers = [1, 2, 3]
combinations = [f"{letter}{number}" for letter in letters for number in numbers]
print(combinations)



