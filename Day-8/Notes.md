# Day 8 - Functions

## Topics Covered

- What is a Function?
- Why Functions are Used
- Creating Functions (`def`)
- Calling Functions
- Parameters
- Arguments
- Return Statement
- Local Variables
- Global Variables

---

##  What is a Function?

A function is a reusable block of code that performs a specific task.

Instead of writing the same code multiple times, we write it once and call it whenever needed.

### Syntax

```python
def function_name():
    # code
```

---

## Calling a Function

```python
def hello():
    print("Hello World")

hello()
```

---

## Parameters and Arguments

### Parameter

A parameter is a variable defined inside the function.

```python
def greet(name):
    print("Hello", name)
```

### Argument

An argument is the actual value passed to the function.

```python
greet("Aryan")
```

Here,

- `name` → Parameter
- `"Aryan"` → Argument

---

## Return Statement

The `return` statement sends a value back to the caller.

```python
def add(a, b):
    return a + b

result = add(10, 20)
print(result)
```

---

##  print() vs return

| print() | return |
|----------|---------|
| Displays output | Sends value back |
| Cannot store the result | Can store the result |
| Function returns `None` | Returns the specified value |

---

## local Variable

A local variable exists only inside the function.

```python
def test():
    x = 10
    print(x)
```

---

## Global Variable

A global variable is declared outside the function and can be accessed inside it.

```python
x = 10

def test():
    print(x)
```

---

## Practice Programs

- Greeting Function
- Square Function
- Cube Function
- Addition Function
- Largest of Two Numbers
- Even or Odd Function
- Largest of Three Numbers (Mentor Challenge)
- Student Greeting System

---

## Key Takeaways

- Functions help avoid code repetition.
- Use `def` to create a function.
- Call a function using its name followed by `()`.
- Parameters receive data.
- Arguments pass data.
- Use `return` when you need the value later.
- Use `print()` only to display output.
- Local variables exist only inside the function.
- Global variables can be accessed throughout the program.

---

## Programs Completed

- ✅ Greeting Function
- ✅ Addition Function
- ✅ Square Function
- ✅ Cube Function
- ✅ Largest Number
- ✅ Even/Odd Function
- ✅ Student Greeting System
- ✅ Mentor Challenge

---

## 📅 Status

**Day 8 Completed Successfully ✅**

---

## 🚀 Next Topic

**Day 9 - Tuples**