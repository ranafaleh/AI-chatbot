import cohere

co = cohere.ClientV2(api_key="w93CVffPPq62YxpM4QfLHF5vVCNRp7Jmj4Ad2StJ")

response = co.chat(
    model="command-a-03-2025",
    messages=[
        {"role": "user", "content": "Say hello in one sentence."}
    ]
)

print(response.message.content[0].text)