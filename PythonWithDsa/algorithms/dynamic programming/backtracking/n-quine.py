N = 3  # Change this value to control how many times it prints

quine = '''N = {0}  # Change this value to control how many times it prints

quine = {1}{2}{1}

for _ in range(N):
    print(quine.format(N, chr(39), quine))'''

for _ in range(N):
    print(quine.format(N, chr(39), quine))
