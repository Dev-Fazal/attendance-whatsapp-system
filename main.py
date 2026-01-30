from fastapi import FastAPI, Request
import requests
import os

app = FastAPI()

WHATSAPP_TOKEN = os.getenv("WHATSAPP_TOKEN")
PHONE_NUMBER_ID = os.getenv("PHONE_NUMBER_ID")

WHATSAPP_URL = f"https://graph.facebook.com/v19.0/{PHONE_NUMBER_ID}/messages"

@app.get("/")
def home():
    return {"status": "Attendance WhatsApp System Running"}

@app.post("/attendance-hook")
async def attendance_hook(request: Request):
    data = await request.json()

    employee_name = data.get("name", "Employee")
    phone = data.get("phone")
    date = data.get("log_date")
    time = data.get("log_time")

    if not phone:
        return {"error": "Phone number missing"}

    message = (
        f"✅ Attendance Recorded\n\n"
        f"Name: {employee_name}\n"
        f"Date: {date}\n"
        f"Time: {time}"
    )

    payload = {
        "messaging_product": "whatsapp",
        "to": phone,
        "type": "text",
        "text": {"body": message}
    }

    headers = {
        "Authorization": f"Bearer {WHATSAPP_TOKEN}",
        "Content-Type": "application/json"
    }

    response = requests.post(WHATSAPP_URL, json=payload, headers=headers)

    return {"status": "Message Sent", "whatsapp_response": response.json()}