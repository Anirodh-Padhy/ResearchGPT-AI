import ollama

# =====================================
# RESEARCH CHAT
# =====================================

def research_chat(

    context,

    question
):

    prompt = f"""

You are an AI Research Assistant.

RESEARCH PAPER:

{context}

QUESTION:

{question}

Provide:

1. Detailed answer

2. Key findings

3. Research insights

4. Academic explanation

"""

    try:

        response = ollama.chat(

            model="phi3",

            messages=[

                {
                    "role": "user",

                    "content": prompt
                }
            ]
        )

        return response["message"]["content"]

    except Exception as e:

        return f"Error connecting to Ollama: {str(e)}"