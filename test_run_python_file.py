from functions.run_python_file import run_python_file


print("Test 1: Calculator without arguments")
print(run_python_file("calculator", "main.py"))

print("\nTest 2: Calculator with arguments")
print(run_python_file("calculator", "main.py", ["3 + 5"]))

print("\nTest 3: Calculator tests")
print(run_python_file("calculator", "tests.py"))

print("\nTest 4: Outside working directory")
print(run_python_file("calculator", "../main.py"))

print("\nTest 5: Nonexistent file")
print(run_python_file("calculator", "nonexistent.py"))

print("\nTest 6: Non-Python file")
print(run_python_file("calculator", "lorem.txt"))
