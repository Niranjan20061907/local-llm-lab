from ollama import chat

response = chat(
    model="qwen3:8b",
    messages=[
        {
            "role": "user",
            "content": "Explain what an operating system is in exactly 100 words.",
        }
    ],
    think=False,
    stream=False,
    options={"num_predict": 120},
)

print(response.message.content)

print("\n" + "=" * 40)
print("PERFORMANCE")
print("=" * 40)

print("Model:", response.model)

print("Prompt tokens:", response.prompt_eval_count)

print("Generated tokens:", response.eval_count)

prompt_time = response.prompt_eval_duration / 1_000_000_000
generation_time = response.eval_duration / 1_000_000_000
total_time = response.total_duration / 1_000_000_000

print("Prompt processing:", round(prompt_time, 2), "seconds")

print("Generation time:", round(generation_time, 2), "seconds")

print("Total time:", round(total_time, 2), "seconds")

tokens_per_second = response.eval_count / generation_time

print("Generation speed:", round(tokens_per_second, 2), "tokens/sec")
