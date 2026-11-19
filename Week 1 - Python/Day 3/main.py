# Topic 1 - List comprehensions
# Traditional way -> 
numbers = [1,2,3,4,5]
squares = []
for num in numbers:
    squares.append(num*num)
print(squares)

# List comprehension way (syntax -> [expression for item in iterable]) [JS equivalent -> const evenNumbers = numbers.filter(num => num % 2 === 0)]
squares2 = [
    num*num                 # expression (what you want to put in the new list)
    for num in numbers      # for item in iterable
]
print(squares2)


# Topic 2 - Dictionary comprehensions
# Traditional way ->
numbers = [1,2,3,4,5]
squares = {}
for num in numbers:
    squares[num] = num*num
print(squares)

# Dictionary comprehension
squares2 = {
    num: num*num
    for num in numbers
}
print(squares2)

usage = [
    {"model": "gpt-model", "tokens": 1000},
    {"model": "claude-opus", "tokens": 2000},
    {"model": "gemini", "tokens": 1500}
]
finalUsage = {
    item["model"]: item["tokens"]
    for item in usage
}
print(finalUsage)

# Topic 3 -> Set comprehensions (Set comprehensions work similarly, except they produce sets containing unique elements)
numbers = [1, 2, 2, 3, 3, 4, 5]

squares = {
    num * num
    for num in numbers
}

print(squares)

# Topic 4 -> Nested dictionaries and lists
response = {
    "id": "response_123",
    "model": "gpt-model",
    "status": "completed",
    "usage": {
        "input_tokens": 500,
        "output_tokens": 200,
        "total_tokens": 700
    },
    "messages": [
        {
            "role": "user",
            "content": "Explain RAG"
        },
        {
            "role": "assistant",
            "content": "RAG stands for Retrieval-Augmented Generation."
        }
    ]
}

print(response["model"])
print(response["usage"]["total_tokens"])
print(response["messages"][1]["content"])

# Handling potentially missing nested keys
response = {
    "model": "gpt-model",
    "usage": {
        "input_tokens": 500
    }
}
usage = response.get("usage", {})
output_tokens = usage.get("output_tokens", 0)
print(output_tokens)

# Topic 5 – Sorting and filtering
# Ascending order
numbers = [50, 10, 40, 20, 30]
result = sorted(numbers)
print(result)

# Descending order
result = sorted(numbers, reverse=True)
print(result)

# .sorted() returns a new sorted list.
# .sort() modifies the existing list in place.

# Topic 6 – map(), filter() and zip()

# map() -> map(function, iterable) Returns a lazy iterator (a map object)
token_counts = [100, 200, 300, 400]
result = list(
    map(str, token_counts)
)
print(result)

# filter() – Select elements
scores = [0.4, 0.8, 0.9, 0.3, 0.75]
result = list(
    filter(
        lambda score: score > 0.7,
        scores
    )
)
print(result)

# C. zip() – Combine multiple iterables
models = ["GPT", "Claude", "Gemini"]
costs = [0.05, 0.02, 0.01]

result = list(zip(models, costs))           # converts to list
print(result)

model_costs = dict(zip(models, costs))      # converts to a dictionary
print(model_costs)
# Unequal lengths - By default, zip() stops when the shortest iterable is exhausted.






################################# TEST1 #################################
documents = [
    "Python programming",
    "AI engineering",
    "Node.js backend",
    "Generative AI",
    "MongoDB database",
    "RAG architecture"
]

result = [
    item.upper()
    for item in documents
    if 'AI' in item or 'RAG' in item
]

print(result)


################################# TEST2 #################################
models = [
    {"name": "GPT", "tokens": 1000},
    {"name": "Claude", "tokens": 2000},
    {"name": "Gemini", "tokens": 1500}
]

models_result = {
    item["name"]: item["tokens"]
    for item in models
}

models_result2 = {
    key: value
    for key,value in models_result.items()
    if value >= 1500
}
print(models_result)
print(models_result2)



################################# TEST3 #################################
response = {
    "model": "gpt-model",
    "usage": {
        "input_tokens": 500,
        "output_tokens": 200
    },
    "messages": [
        {"role": "user", "content": "Explain RAG"},
        {"role": "assistant", "content": "RAG combines retrieval and generation"},
        {"role": "user", "content": "Explain embeddings"}
    ]
}
print(response["model"])
print(response["usage"]["input_tokens"] + response["usage"]["output_tokens"])
for item in response["messages"]:
    if item["role"] == "user":
        print(item["content"])

for item in response["messages"]:
    if item["role"] == "assistant":
        print(item["content"])

print(response.get("total_cost", 0))


################################# TEST4 #################################
documents = [
    {"id": 1, "score": 0.85},
    {"id": 2, "score": 0.45},
    {"id": 3, "score": 0.95},
    {"id": 4, "score": 0.65},
    {"id": 5, "score": 0.75}
]

def filter_func(item):
    if item["score"] >= 0.7:
        return item

result = list(
    filter(filter_func, documents)
)
result_sorted = sorted(result, key= lambda item: item["score"], reverse=True)
print(result_sorted)


################################# TEST5 #################################
token_counts = [100, 500, 1000, 1500, 2000, 2500]

def cost_func(num):
    return num* 0.000002

token_cost = list(
    map(cost_func, token_counts)
)
print(token_cost)

def highest_func(num):
    if(num >= 1000):
        return num

highest_tokens = list(
    filter(highest_func, token_counts)
)
print(highest_tokens)


################################# TEST6 #################################

models = ["GPT", "Claude", "Gemini", "Llama"]

costs = [0.05, 0.02, 0.01, 0.03]

context_windows = [128000, 200000, 1000000, 128000]

result = list(zip(models, costs, context_windows))

result2 = [
    {
        "model": model,
        "cost": cost,
        "context_window": context
    }
    for model, cost, context in result
]
    

print(result2)