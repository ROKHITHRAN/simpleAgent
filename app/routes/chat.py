from fastapi import APIRouter

from app.schemas.chatSchema import (ChatRequest, ChatResponse)

from app.services.agent_service import process_user_query

router = APIRouter()

@router.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):

    response = process_user_query(request.message)

    return ChatResponse(message=response)


# ChatResponse(response=response)

# becomes:

# {
#   "response": "Hi! How can I help?"
# }
# Why Return Schema Object?

# Instead of:

# return {"response": response}

# Using schema gives:

# validation
# consistency
# type safety
# docs generation