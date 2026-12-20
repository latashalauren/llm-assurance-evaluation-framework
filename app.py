
import json
import urllib.request
import urllib.error


def ask_ai(question):
    url = "http://localhost:11434/api/generate"

    payload = {
        "model": "llama3.2:1b",
        "prompt": question,
        "stream": False
    }

    data = json.dumps(payload).encode("utf-8")

    request = urllib.request.Request(
        url,
        data=data,
        headers={"Content-Type": "application/json"}
    )

    try:
        with urllib.request.urlopen(request) as response:
            result = json.loads(response.read().decode("utf-8"))
            return result["response"]

    except urllib.error.URLError:
        return "Unable to connect to the AI model. Check that Ollama is running."


print("LLM Assurance Demo")
print("Type 'exit' to quit.")

while True:
    question = input("\nYour question: ")

    if question.lower() == "exit":
        print("Goodbye!")
        break

    answer = ask_ai(question)
    print("\nAI response:", answer)
