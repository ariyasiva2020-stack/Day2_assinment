
import json
from urllib.request import Request, urlopen
from urllib.error import URLError, HTTPError


# 1. Ollama configuration
OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL = "qwen3.5:4b"


# 2. Reference information
REFERENCE_DATA = """
Tamil Solar Calendar Months:

1. சித்திரை
2. வைகாசி
3. ஆனி
4. ஆடி
5. ஆவணி
"""


# 3. Get question from user
question = input("Enter your question: ").strip()


if not question:
    print("Please enter a question.")

else:

    # 4. Prepare messages
    messages = [
        {
            "role": "system",
            "content": """
            You are a helpful Tamil assistant.
            Use only the provided reference information.
            Do not invent information.
            If information is unavailable, say:
            Not available in the reference.
            Answer briefly in Tamil.
            """
        },
        {
            "role": "user",
            "content": f"""
            Reference Information:
            {REFERENCE_DATA}

            Question:
            {question}
            """
        }
    ]


    # 5. Prepare API request
    payload = {
        "model": MODEL,
        "messages": messages,
        "stream": False,
        "think": False,
        "options": {
            "temperature": 0.2,
            "num_predict": 128
        }
    }


    try:

        request = Request(
            OLLAMA_URL,
            data=json.dumps(
                payload,
                ensure_ascii=False
            ).encode("utf-8"),
            headers={
                "Content-Type": "application/json"
            },
            method="POST"
        )


        # 6. Send request to Ollama
        with urlopen(request, timeout=300) as response:

            result = json.loads(
                response.read().decode("utf-8")
            )


        # 7. Display AI response
        answer = result["message"]["content"]

        print("\n========== LOCAL AI ANSWER ==========")
        print(answer)
        print("=====================================")


    except HTTPError as error:

        print("HTTP Error:", error.code)
        print(error.read().decode("utf-8", errors="replace"))

    except URLError:

        print("Cannot connect to Ollama.")
        print("Please check whether Ollama is running.")

    except Exception as error:

        print("Unexpected error:", error)
