
from openai import OpenAI

# Initialize OpenAI client
client = OpenAI()

# Send a request to OpenAI
response = client.responses.create(
    model="gpt-5",
    input="In one sentence, what is OpenAI?"
)

# Display the response
print("AI Response:")
print(response.output_text)
