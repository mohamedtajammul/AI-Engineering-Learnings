# Topic 1 - Synchronous vs asynchronous programming
# Synchronous execution
import time

def task_one():
    print("Task 1 started")
    time.sleep(2)
    print("Task 1 completed")

def task_two():
    print("Task 2 started")
    time.sleep(2)
    print("Task 2 completed")

start = time.time()

task_one()
task_two()

print("Total time:", time.time() - start)

# Task 1 started
# (wait 2 seconds)
# Task 1 completed

# Task 2 started
# (wait 2 seconds)
# Task 2 completed

# Approximately 4 seconds
# The second task waits until the first task finishes.

# Asynchronous execution
import asyncio
import time

async def task_one():
    print("Task 1 started")
    await asyncio.sleep(2)
    print("Task 1 completed")

async def task_two():
    print("Task 2 started")
    await asyncio.sleep(2)
    print("Task 2 completed")

async def main():
    start = time.time()

    await asyncio.gather(
        task_one(),
        task_two()
    )

    print("Total time:", time.time() - start)

asyncio.run(main())

# Task 1 started
# Task 2 started
# (wait approximately 2 seconds)
# Task 1 completed
# Task 2 completed

# Both tasks can make progress during the same waiting period.

# async & await

# JavaScript	    Python
# async function	async def
# await         	await
# Promise	        Coroutine / awaitable
# Promise.all()	    asyncio.gather()
# Event loop	    asyncio event loop
# setTimeout()	    asyncio.sleep() for async delays

# Topic 4 - asyncio.gather() and task management
import asyncio

async def generate_embedding(document):
    print(f"Generating embedding: {document}")

    await asyncio.sleep(2)

    return f"Embedding for {document}"


async def main():

    results = await asyncio.gather(
        generate_embedding("Document 1"),
        generate_embedding("Document 2"),
        generate_embedding("Document 3")
    )

    print(results)


asyncio.run(main())

# All three operations can run concurrently.
# The results are returned as a list in the same order as the supplied awaitables.
# Limiting concurrency with Semaphore


# Topic 5 - Testing with pytest ( pip install pytest )

# Testing asynchronous functions
import pytest
import asyncio

async def generate_response(prompt):
    await asyncio.sleep(1)
    return f"Response to {prompt}"


@pytest.mark.asyncio
async def test_generate_response():
    result = await generate_response("Explain RAG")

    assert result == "Response to Explain RAG"