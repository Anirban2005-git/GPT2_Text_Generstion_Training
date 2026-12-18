
from gradio_client import Client

# Connect to the GPT-2 model running in Google Colab
COLAB_URL = "https://8a27bdbbf23c7adc79.gradio.live"

print("=" * 50)
print("GPT-2 TEXT GENERATION PROJECT")
print("=" * 50)

try:
    client = Client(COLAB_URL)
    print("Connected to GPT-2 model successfully!")

    while True:
        prompt = input("\nEnter your prompt (or type exit): ")

        if prompt.lower() == "exit":
            print("Program closed.")
            break

        if not prompt.strip():
            print("Please enter a prompt.")
            continue

        print("\nGenerating text...")

        result = client.predict(
            prompt,
            api_name="/generate_text"
        )

        print("\nGENERATED OUTPUT:")
        print(result)

except Exception as e:
    print("\nConnection error:", e)
    print("Check whether your Google Colab notebook is still running.")
