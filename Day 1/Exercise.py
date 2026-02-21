import math


class LLMResponse:

    total_calls = 0
    total_spend = 0

    def __init__(
        self,
        model_name,
        prompt,
        response_text,
        input_tokens,
        output_tokens,
        latency_ms,
        cost_per_token,
    ):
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

    def __str__(self):
        return self.summary()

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


# response_ChatGPT = LLMResponse(
#     model_name="gpt-04-mini",
#     prompt="What is RAG?",
#     response_text="RAG stands for Retrieval Augmented Generation. It is a technique...",
#     input_tokens=15,
#     output_tokens=335,
#     latency_ms=1200.5,
#     cost_per_token=0.00001,
# )

# response_Gemini = LLMResponse(
#     model_name="gemini",
#     prompt="What is RAG?",
#     response_text="Retrieval Augmented Generation or RAG is a method that...",
#     input_tokens=12,
#     output_tokens=280,
#     latency_ms=800.3,
#     cost_per_token=0.000005,
# )


# print(response_ChatGPT)
# print(response_Gemini)
# print(response_ChatGPT.summary())
# print(response_Gemini.summary())
# print(response_ChatGPT.is_cheaper_than(response_Gemini))
# print(LLMResponse.total_calls)
# print(f"Total spend across all API calls: ${LLMResponse.total_spend:.6}")
