from ollama import chat

stream = chat(
    model="qwen3:8b",
    messages=[{"role": "user", "content": "Explain how a CPU executes a program."}],
    think=False,
    stream=True,
)

for chunk in stream:
    print(chunk.message.content, end="", flush=True)

print()
