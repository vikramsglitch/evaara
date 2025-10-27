import requests

OLLAMA_API = "http://localhost:11434/api/generate"

def chat_with_evara(user_input):
    payload = {
        "model": "evara",  # use your custom model
        "prompt": user_input,
        "stream": True
    }

    response = requests.post(OLLAMA_API, json=payload)
    reply = response.json()["response"]
    return reply.strip()

if __name__ == "__main__":
    print("💙 Evara (Your Virtual Friend) 💙")
    print("Type 'exit' to end the chat.\n")
    
    while True:
        user_input = input("You: ")
        if user_input.lower() in ["exit", "quit"]:
            print("Evara: Take care! I’m always here when you need me. 💙")
            break

        reply = chat_with_evara(user_input)
        print("Evara:", reply)
