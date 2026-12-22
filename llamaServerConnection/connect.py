from openai import OpenAI

def connectLLM(userQuery:str, retrievedContext: str):
    client = OpenAI(
        base_url="http://localhost:8080/v1",
        api_key="sk-no-key-required"
    )

    response = client.chat.completions.create(
        model="local-model",
        messages=[ 
            {"role": "user", "content": (f"""User Question: {userQuery} + "\n\n" + Retrieved Context:{retrievedContext}""") },
            {"role": "system", "content": "You are a legal information assistant specializing in the Hawaii Revised Statutes. Answer questions using only the provide context. If the context does not contain enough information to answer the question, clearly state that."}    
        ],
        temperature=0.2
    )

    print()
    print(f"Reponse choices: {response.choices[0].message.content}")

# connectLLM()