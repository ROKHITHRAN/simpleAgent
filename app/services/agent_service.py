import json

from app.prompts.system_prompt import SYSTEM_PROMPT

from app.services.llm_service import generate_response
from app.services.tool_executor import execute_tool

def process_user_query(user_query: str):

    messages = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        },
        {
            "role": "user",
            "content": user_query
        }
    ]

    llm_response = generate_response(messages)
    print("\nUSER QUERY:")
    print(user_query)

    print("\nLLM RESPONSE:")
    print(llm_response)

    try:

        tool_call = json.loads(llm_response)

        tool_name = tool_call["tool"]
        arguments = tool_call["arguments"]

        tool_result = execute_tool(tool_name, arguments)

        print("\nTOOL RESULT:")
        print(tool_result)


        messages.append({
            "role": "assistant",
            "content": llm_response
        })

        messages.append({
            "role": "user",
            "content": f"Tool Result:\n{tool_result}"
        })

        final_response = generate_response(messages)

        print("\nFINAL RESPONSE:")
        print(final_response)
        
        return final_response

    except:

        return llm_response