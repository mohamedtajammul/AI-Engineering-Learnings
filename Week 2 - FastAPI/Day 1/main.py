# Topic 1 - FastAPI Architecture 

# FastAPI is a modern Python web framework used to build APIs.
# FastAPI is built on top of two important technologies:
# 1. Starlette: Provides the underlying ASGI web framework functionality, including routing, middleware, request handling and responses.
# 2. Pydantic: Handles data validation, parsing and serialization.


# Let's understand how a request flows
# Imagine your frontend sends:
# POST /ai/generate
# Content-Type: application/json
# {
#     "prompt": "Explain RAG",
#     "model": "gpt-4o"
# }


# Conceptually, the request goes through these stages:
# 1. Uvicorn receives the HTTP request.
# 2. Uvicorn translates the HTTP interaction into ASGI messages.
# 3. FastAPI receives the ASGI request.
# 4. Middleware executes.
# 5. FastAPI identifies the matching route.
# 6. Dependencies are resolved.
# 7. Pydantic validates the incoming request body.
# 8. Your endpoint executes.
# 9. FastAPI prepares and serializes the response.
# 10. The ASGI server sends the HTTP response to the client.
# This is an important distinction: FastAPI is not itself responsible for accepting TCP connections. 
# That responsibility belongs to the server, such as Uvicorn.


# Topic 2 - WSGI ( Web Server Gateway Interface ) vs ASGI ( Asynchronous Server Gateway Interface )
# WSGI -    It is a standard interface that defines how a Python web server communicates with a Python web application.
# Before ASGI became popular, Python frameworks such as Flask and Django traditionally used WSGI.
# When the function performs a blocking database operation, the worker handling that request remains occupied until the operation completes.
# You can handle multiple requests using multiple worker processes or threads, but the traditional WSGI interface itself does not provide native asynchronous request handling.

# ASGI - It was introduced to support asynchronous Python applications and communication patterns that go beyond traditional HTTP request-response handling.
# Unlike traditional WSGI, ASGI supports asynchronous execution through Python's async and await mechanisms.