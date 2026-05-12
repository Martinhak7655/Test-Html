import jinja2
import psycopg2
import uvicorn
import telebot
from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

app = FastAPI()
templates = Jinja2Templates(directory="templates")

conn = psycopg2.connect(
    host="localhost",
    database="testlogin",
    user="postgres",
    password="MH2012"
)
cursor = conn.cursor()

BOT_TOKEN = "8891852807:AAFLP0U9-UN2fa9GNGNE4BxY0QpUHg_9ZN8"
bot = telebot.TeleBot(BOT_TOKEN)

users = '''
    CREATE TABLE IF NOT EXISTS users(
        id SERIAL PRIMARY KEY,
        name TEXT NOT NULL,
        last_name TEXT NOT NULL,
        mail TEXT NOT NULL,
        text TEXT NOT NULL,
        create_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );
'''
cursor.execute(users)
conn.commit()

@app.get("/", response_class=HTMLResponse)
def page(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/api/login")
def login(name: str = Form(...), last_name: str = Form(...), mail: str = Form(...), text: str = Form(...)):
    insert = '''
        INSERT INTO users (name, last_name, mail, text) VALUES (%s, %s, %s, %s);
    '''
    cursor.execute(insert, (name, last_name, mail, text,))
    conn.commit()

    bot.send_message(6422967638, f"Name: {name}\nLast Name: {last_name}\nMail: {mail}\nProblem: {text} ")

uvicorn.run(app, host="127.0.0.1", port=8000)