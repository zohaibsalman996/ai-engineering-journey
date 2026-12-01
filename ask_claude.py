import anthropic

client = anthropic.Anthropic()

response = client.messages.create(
    model="claude-haiku-5-5",
    max_tokens=300,
    messages=[{"role": "user", "content": "In two sentences, what is an offset mortgage?"}],
)

print(response.content[0].text)
print("Tokens in:", response.usage.input_tokens, "| Tokens out:", response.usage.output_tokens)

