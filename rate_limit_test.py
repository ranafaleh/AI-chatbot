import cohere

co = cohere.ClientV2(api_key="cohere_VVZGUS7ggpYMIVnJXck6pTtH0oKKV3jHx5IkJndJ3p7m9g")

response = co.chat(
    model="command-r7b-12-2024",
    max_tokens=40,
    messages=[
        {"role": "user", "content": "Say hello."}
    ]
)

print(response.message.content[0].text)