from fastapi import FastAPI 
from pydantic import BaseModel

app = FastAPI() 

class CreateTicket(BaseModel): 
    customer_email: str
    problem: str

class TicketResponse(CreateTicket):
    id: int
    status: str 

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/tickets", response_model= TicketResponse, status_code= 201)
def ticket(ticket: CreateTicket):
    return {"customer_email": ticket.customer_email,
             "problem": ticket.problem,
               "id": 1,
                 "status":"open"}

