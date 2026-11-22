# Topic 1 – Scope and namespaces
# The LEGB rule ( Local, Enclosing, Global, Built-in)
name = "Global"

def greet():
    name = "Local"
    print(name)

greet()

print(name)

# global - The global keyword tells Python that the assignment refers to the module-level variable.
# nonlocal - This is used when you want to modify a variable in an enclosing function.
# nonlocal does not refer to the global scope. It refers to the nearest enclosing function scope.
def outer():
    temperature = 0.7

    def inner():
        nonlocal temperature
        temperature = 0.3

    inner()

    print(temperature)

outer()

# Topic 2 – Closures
def outer():
    message = "Hello from outer"

    def inner():
        print(message)

    return inner


result = outer()

result()

# Topic 3 – Decorators
# A decorator allows you to modify or extend the behaviour of an existing function without changing its original implementation.
def my_decorator(func):

    def wrapper():
        print("Before function execution")

        func()

        print("After function execution")

    return wrapper

def greet():
    print("Hello!")
greet = my_decorator(greet)
greet()

# alternate way using @
@my_decorator
def greet():
    print("Hello!")

# decorators with arguments
def my_decorator(func):

    def wrapper(*args, **kwargs):
        print("Before execution")

        result = func(*args, **kwargs)

        print("After execution")

        return result

    return wrapper

@my_decorator
def generate_response(prompt, model):
    return f"{model} generated response for: {prompt}"


result = generate_response(
    "Explain RAG",
    model="gpt-model"
)

print(result)

# Topic 4 – Iterators and iterable protocol
# A. Iterable vs iterator
# Iterable: An object that can provide an iterator. (List, Tuples, Strings, Dictionaries, Sets)
# Iterator: An object that produces values one at a time.
numbers = [10, 20, 30]

iterator = iter(numbers)

print(next(iterator))
print(next(iterator))
print(next(iterator))

# B. How a for loop works internally
numbers = [10, 20, 30]

for num in numbers:
    print(num)

# internally python does something like this:
numbers = [10, 20, 30]

iterator = iter(numbers)

while True:
    try:
        num = next(iterator)
        print(num)
    except StopIteration:
        break

# iter() obtains an iterator.
# next() retrieves the next item.
# StopIteration signals that iteration is finished.

# C. Building a custom iterator ( Python allows you to create your own iterator using two special methods: )
# __iter__()
# __next__()

class NumberIterator:

    def __init__(self, limit):
        self.current = 1
        self.limit = limit

    def __iter__(self):
        return self

    def __next__(self):
        if self.current <= self.limit:
            value = self.current
            self.current += 1
            return value

        raise StopIteration


numbers = NumberIterator(3)

for num in numbers:
    print(num)


# Topic 5 – Type hints
def calculate_cost(
    tokens: int,
    cost_per_token: float
) -> float:

    return tokens * cost_per_token

# Topic 6 – Optional, Union and Any ( These are commonly used when defining more flexible Python interfaces)
# A. Optional ( Sometimes a function may return a string or None )
from typing import Optional

def get_model_response(success: bool) -> Optional[str]:

    if success:
        return "Response generated"

    return None
# Optional[str] means: str | None

# B. Union ( Suppose a function accepts either an integer or string )
from typing import Union

def process_input(value: Union[str, int]):
    print(value)

# C. Any ( Allow any type of data )
from typing import Any

def process_response(response: Any) -> Any:
    return response


# Topic 7 – Pydantic ( Pydantic is a Python library used for data validation, parsing and serialization using Python type annotations)
# similar to zod from express
from pydantic import BaseModel

class User(BaseModel):
    name: str
    age: int
    email: str


user = User(
    name="John",
    age=28,
    email="john@example.com"
)

print(user)

# Using Field for constraints (Pydantic provides Field() for adding validation rules and metadata.)
from pydantic import BaseModel, Field

class AIRequest(BaseModel):
    prompt: str = Field(min_length=1, max_length=5000)
    temperature: float = Field(ge=0, le=2)
    max_tokens: int = Field(gt=0, le=100000)





################################# TEST1 #################################
def create_model_config(model_name, temperature):
    def get_config():
        return {
            "model_name": model_name,
            "temperature": temperature
        }
    return get_config

gpt_config = create_model_config("GPT", 0.3)
claude_config = create_model_config("Claude", 0.5)
print(gpt_config())
print(claude_config())


################################# TEST2 #################################
import functools

def log_execution(func):
    @functools.wraps(func)  # preserve the functions original metadata
    def wrapper(*args, **kwargs):

        print("Function started")
        result = func(*args, **kwargs)
        print("Function completed")
        return result

    return wrapper

@log_execution
def generate_response(prompt, model):
    return f"[{model}] Response to: {prompt}"

output = generate_response("Explain decorators in Python.", model="gpt-4o")
print("Returned:", output)

################################# TEST3 #################################
class DocumentIterator:
    def __init__(self, documents):
        self.documents = documents
        self.index = 0
        self.len = len(documents)

    def __iter__(self):
        return self

    def __next__(self):
        if self.index >= len(self.documents):
            raise StopIteration

        document = self.documents[self.index]
        self.index += 1 
        return document


documents = ["doc1", "doc2", "doc3"]
iterator = DocumentIterator(documents)
for doc in iterator:
    print(doc)



################################# TEST4 #################################

from typing import Optional
from pydantic import BaseModel, Field, ValidationError


class AIRequest(BaseModel):
    prompt: str = Field(..., min_length=1)
    model: str
    temperature: float = Field(..., ge=0.0, le=2.0)
    max_tokens: int = Field(..., gt=0)
    system_prompt: Optional[str] = None


# 1. Create a valid instance
valid_request = AIRequest(
    prompt="Explain Pydantic field validation.",
    model="gemini-2.5-pro",
    temperature=0.7,
    max_tokens=1024,
)

# 2. Print the validated object
print("Validated object:", valid_request)