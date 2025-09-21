from openai import OpenAI

# client=OpenAI()
client=OpenAI(
    api_key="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",
)  

completion = client.chat.completions.create(
  model="gpt-3.5-turbo",   # fast + cheap model, you can also use "gpt-4o"
    messages=[
        {"role": "system", "content": "You are Jarvis, a helpful AI assistant."},
        {"role": "user", "content": "what is coding"}
    ]
)
print(completion.choices[0].message)
