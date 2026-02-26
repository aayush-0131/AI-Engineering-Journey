import math


class LLMResponse:

    total_calls = 0
    total_spend = 0

    def __init__(self,model_name,prompt,response_text,input_tokens,output_tokens,latency_ms,cost_per_token,):
        self.model_name = model_name
        self.prompt = prompt
        self.response_text = response_text
        self.input_tokens = input_tokens
        self.output_tokens = output_tokens
        self.latency_ms = latency_ms
        self.cost_per_token = cost_per_token

        LLMResponse.total_calls += 1
        LLMResponse.total_spend += self.total_cost()

    def total_tokens(
        self,
    ):  # This def is called a method which is used to perform some action on the attributes of the class. This method will return the total number of tokens used in the response.
        return self.input_tokens + self.output_tokens

    def total_cost(self):
        return self.total_tokens() * self.cost_per_token

    def words_per_second(self):
        text = self.response_text or ""
        total_words = len(text.split())
        latency = float(self.latency_ms) / 1000.0
        if latency <= 0:
            return float("inf")

        return total_words / latency

    def summary(self):
        return f"Model: {self.model_name} | Tokens: {self.total_tokens()} | Cost: ${self.total_cost():.6} | Speed: {self.words_per_second()} w/s"

    def is_cheaper_than(self, other):
        if self.total_cost() < other.total_cost():
            return f"{self.model_name} response is cheaper than {other.model_name} response."
        elif self.total_cost() > other.total_cost():
            return f"{other.model_name} response is cheaper than {self.model_name} response"
        else:
            return "Both models have the same cost."

    def __repr__(self):
        return "LLMResponse('{}','{}','{}','{}','{}','{}','{}')".format(self.model_name,self.prompt,self.response_text,self.input_tokens,self.output_tokens,self.latency_ms,self.cost_per_token)

    def __str__(self):
        return self.summary()

    def __len__(self):
        return (self.total_tokens())

    def __add__(self,other):
        return {"total_tokens": self.total_tokens() + other.total_tokens() , "total_cost": self.total_cost() + other.total_cost(), "models": [self.model_name,other.model_name]}

    def __eq__(self, other):
        if self.total_cost() == other.total_cost() :
            return True
        else:
            return False

    def __lt__(self,other):
        if self.total_cost() < other.total_cost():
            return True
        else:
            return False

    @classmethod
    def from_dict(cls, data):
        model = data["model"]
        prompt = data["prompt"]
        response = data["response"]
        in_tokens = data["in_tokens"]
        out_tokens = data["out_tokens"]
        latency = data["latency"]
        cost_per_token = data["cost_per_token"]
        return cls(model, prompt, response, in_tokens, out_tokens, latency, cost_per_token)

    @staticmethod
    def estimate_tokens(text):
        return math.ceil(len(text) / 4)

class ChatResponse(LLMResponse):

    def __init__(self,model_name,prompt,response_text,input_tokens,output_tokens,latency_ms,cost_per_token,conversation_id,turn_number,):
        super().__init__(model_name,prompt,response_text,input_tokens,output_tokens,latency_ms,cost_per_token)
        self.conversation_id=conversation_id
        self.turn_number=turn_number

    def is_first_turn(self):
        if self.turn_number == 1:
            return True
        else:
            return False

    def summary(self):
        return f"{super().summary()}| Turn : {self.turn_number}"




class RAGResponse(LLMResponse):

    def __init__(self,model_name,prompt,response_text,input_tokens,output_tokens,latency_ms,cost_per_token,num_chunks_retreived,source_documents):
        super().__init__(model_name,prompt,response_text,input_tokens,output_tokens,latency_ms,cost_per_token)
        self.num_chunks_retreived = num_chunks_retreived
        self.source_documents = source_documents

    def add_source(self,source):
        if source not in self.source_documents:
            self.source_documents.append(source)

    def remove_source(self,source):
        if source in self.source_documents:
            self.source_documents.remove(source)

    def show_sources(self):
        for i,source in enumerate(self.source_documents):
            print(f"source {i+1} : {source}")



    def summary(self):
        return f"{super().summary()} | Sources:{self.num_chunks_retreived}"







chat = ChatResponse(
    model_name="gpt-4o",
    prompt="What is Python?",
    response_text="Python is a programming language...",
    input_tokens=10,
    output_tokens=50,
    latency_ms=400.0,
    cost_per_token=0.00001,
    conversation_id="conv_123",
    turn_number=1
)

print(chat)
print(chat.is_first_turn())
print(chat.total_cost())

rag = RAGResponse(
    model_name="gpt-4o",
    prompt="What was Tesla's revenue?",
    response_text="Tesla's Q3 revenue was...",
    input_tokens=20,
    output_tokens=100,
    latency_ms=900.0,
    cost_per_token=0.00001,
    num_chunks_retreived=3,
    source_documents=[
        "annual_report.pdf",
        "balance_sheet.pdf",
        "earnings_call.pdf"
    ]
)

print(rag)
rag.show_sources()

print(rag.total_cost())

print("---")

print(f"Total API calls: {LLMResponse.total_calls}")
print(f"Total spend: ${LLMResponse.total_spend:.6f}")

print(LLMResponse.estimate_tokens("Hello World"))
print(LLMResponse.estimate_tokens("What is Retrieval Augumented Generation?"))


api_data = {
    "model": "gpt-4o",
    "prompt": "What is AI?",
    "response": "AI is artificial intelligence...",
    "in_tokens": 10,
    "out_tokens": 50,
    "latency": 650.0,
    "cost_per_token": 0.00001,
}
r = LLMResponse.from_dict(api_data)
print(r)
print(r.model_name)
print(r.total_tokens())
print(r.total_cost())


response_ChatGPT = LLMResponse(
    model_name="gpt-04-mini",
    prompt="What is RAG?",
    response_text="RAG stands for Retrieval Augmented Generation. It is a technique...",
    input_tokens=15,
    output_tokens=335,
    latency_ms=1200.5,
    cost_per_token=0.00001,
 )

response_Gemini = LLMResponse(
    model_name="gemini",
    prompt="What is RAG?",
    response_text="Retrieval Augmented Generation or RAG is a method that...",
    input_tokens=12,
    output_tokens=280,
    latency_ms=800.3,
    cost_per_token=0.000005,
)


print(response_ChatGPT)
print(response_Gemini)
print(response_ChatGPT.summary())
print(response_Gemini.summary())
print(response_ChatGPT.is_cheaper_than(response_Gemini))
print(LLMResponse.total_calls)
print(f"Total spend across all API calls: ${LLMResponse.total_spend:.6}")


# ──────────────────────────────────
# TESTING DUNDER METHODS
# ──────────────────────────────────

print("=== TESTING __repr__ ===")
print(repr(response_ChatGPT))
# Should print something like: LLMResponse('gpt-04-mini', 'What is RAG?', ...)

print()

print("=== TESTING __len__ ===")
print(len(response_ChatGPT))    # Should print: 350
print(len(response_Gemini))     # Should print: 292

print()

print("=== TESTING __add__ ===")
combined = response_ChatGPT + response_Gemini
print(combined)
# Should print a dictionary with total_tokens, total_cost, models

print()

print("=== TESTING __eq__ ===")
print(response_ChatGPT == response_Gemini)   # Should print: False (different costs)
print(response_ChatGPT == response_ChatGPT)  # Should print: True (same object, same cost)

print()

print("=== TESTING __lt__ ===")
print(response_Gemini < response_ChatGPT)    # Should print: True (gemini is cheaper)
print(response_ChatGPT < response_Gemini)    # Should print: False

print()

print("=== TESTING sorted() — THE MAGIC ===")
responses = [response_ChatGPT, response_Gemini]
cheapest = sorted(responses)
print(f"Cheapest model: {cheapest[0].model_name}")
# Should print: Cheapest model: gemini
