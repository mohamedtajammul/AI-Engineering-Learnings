# Topic 1 - Classes and objects
class AIModel:

    def __init__(self, name, temperature):
        self.name = name
        self.temperature = temperature

    def generate_response(self, prompt):
        return f"{self.name} generated a response to: {prompt}"

model = AIModel("GPT", 0.7)
print(model.generate_response("Explain RAG"))

# __init__()  -> A special method that initializes an object when it's created.
# Python automatically invokes __init__() during object construction.
# self - refers to the current instance of the class

# Instance attributes vs class attributes
class AIModel:

    provider = "OpenAI"  # Class attribute

    def __init__(self, name):
        self.name = name  # Instance attribute


model1 = AIModel("GPT-4")
model2 = AIModel("GPT-5")

print(model1.name)
print(model2.name)

print(model1.provider)
print(model2.provider)

# Four OOPs concepts ( Encapsulation, Abstraction, Inheritance, Polymorphism)


# Topic 2 - Inheritance vs Composition
# Inheritance - A class inherits functionality from another class.
class LLM:

    def __init__(self, model_name):
        self.model_name = model_name

    def generate(self, prompt):
        return f"{self.model_name}: {prompt}"


class OpenAIModel(LLM):

    def provider(self):
        return "OpenAI"


class GeminiModel(LLM):

    def provider(self):
        return "Google"

# Composition - Composition means building a class using objects of other classes rather than inheriting their functionality.
class EmbeddingService:

    def create_embedding(self, text):
        return f"Embedding generated for: {text}"


class VectorDatabase:

    def store(self, embedding):
        print("Stored:", embedding)


class RAGPipeline:

    def __init__(self, embedding_service, vector_database):
        self.embedding_service = embedding_service
        self.vector_database = vector_database

    def index_document(self, document):
        embedding = self.embedding_service.create_embedding(document)
        self.vector_database.store(embedding)


embedding_service = EmbeddingService()
vector_database = VectorDatabase()

rag = RAGPipeline(embedding_service, vector_database)

rag.index_document("Introduction to RAG")

# Inheritance: an OpenAI model is an LLM.
# Composition: a RAG pipeline has an embedding service and vector database.

# Topic 3 - Dataclasses (Python provides dataclasses to reduce boilerplate when creating classes primarily intended to hold data)
from dataclasses import dataclass

@dataclass
class ModelConfig:
    model: str
    temperature: float
    max_tokens: int = 100000 # default value


config = ModelConfig("GPT", 0.7, 1000)

print(config)

# Python automatically generates useful methods such as __init__() and __repr__()


# Topic 4 - Context Managers ( The with statement manages setup and cleanup automatically )
class DatabaseConnection:

    def __enter__(self):
        print("Database connection opened")
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        print("Database connection closed")


with DatabaseConnection() as db:
    print("Executing database query")

# __enter__() runs when entering the with block.
# __exit__() runs when leaving it, including when an exception occurs.




# Topic 5 - Generators and yield

def get_documents():
    yield "doc1"
    yield "doc2"
    yield "doc3"


documents = get_documents()

print(next(documents))
print(next(documents))
print(next(documents))

# Unlike return, which exits a function, yield:
# 1. Produces a value.
# 2. Pauses the function's execution.
# 3. Preserves its local state.
# 4. Resumes execution when the next value is requested.





################################# TEST1 #################################
class LLM:
    def __init__(self, model, temperature):
        self.model = model
        self.temperature = temperature

    def generate_response(self):
        return f"This is {self.model} with {self.temperature} temperature"

class OpenAI(LLM):
    def provider(self):
        return f"This is OpenAI provider"

class Gemini(LLM):
    def provider(self):
        return f"This is Gemini provider"

openai = OpenAI("openAi", 0.4)
gemini = Gemini("gemini", 0.7)

print(openai.generate_response())
print(gemini.generate_response())



################################# TEST2 #################################
class LLM:
    def __init__(self, name):
        self.name = name

    def get_provider(self):
        return f"This provider is from Main LLM"

class OpenAIModel(LLM):
    def get_provider(self):
        return f"This provider is from OpenAI Model"

class GeminiModel(LLM):
    def get_provider(self):
        return f"This provider is from Gemini Model"

openai = OpenAIModel("openai")
gemini = GeminiModel("gemini")
print(openai.get_provider())
print(gemini.get_provider())




################################# TEST3 #################################
class EmbeddingService:
    def generate_embeddings(self, text):
        return f"Generated embeddings for {text}"

class VectorDatabase:
    def store(self, embeddings):
        return f"Stored embeddings"

class RAGPipeline:
    def __init__(self, embeddingsService, vectorDatabaseService):
        self.embeddingsService = embeddingsService
        self.vectorDatabaseService = vectorDatabaseService

    def generate_index(self, document):
        embeddings = self.embeddingsService.generate_embeddings(document)
        self.vectorDatabaseService.store(embeddings)

embeddings = EmbeddingService()
vectorDatabase = VectorDatabase()

rag = RAGPipeline(embeddings, vectorDatabase)
rag.generate_index("Hello")




################################# TEST4 #################################

from dataclasses import dataclass

@dataclass
class ModelConfig:
    model: str = "AI Model"
    temperature: float = 1
    max_tokens: int = 1000000



################################# TEST5 #################################

def document_generator():
    documents = ["doc1", "doc2", "doc3", "doc4", "doc5"]
    for doc in documents:
        yield doc