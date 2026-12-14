from fastapi import FastAPI
from pydantic import BaseModel

# User sends "string" the qustion 
# found the answer  sends "string" the article + answer
# not found send "string" there is no answer  need  ask again

class AskRequest(BaseModel):
    question:str

class AskResponse(BaseModel):
    found : bool
    answer : str | None
    article: str | None


app = FastAPI()

# @app.post("/ask")
# async def ask(request_body : AskRequest):
#     if request_body.question == "كيف أقدم على إجازة؟":
#         return {"answer":"يمكنك استخدام تطبيق جسر حسب السياسه المعلنه  في 22",
#                 "article":"سياسه 22: يسمح ب استخدام لابوبو   مثل جسر مافيني اكتب"}
#     return {"Erorr":"Sorry! answer not found "}
@app.post("/ask", response_model=AskResponse)
async def ask(request_body : AskRequest):
    if request_body.question == "كيف أقدم على إجازة؟":
        return {"found":True,
                "answer":"يمكنك استخدام تطبيق جسر حسب السياسه المعلنه  في 22" ,
                "article":"سياسه 22: يسمح ب استخدام لابوبو   مثل جسر مافيني اكتب"
                }
    return {"found": False, "answer": None, "article": None}