from fastapi import FastAPI
from database import engine , Base

app = FastAPI()
Base.metadata.create_all(bind=engine)


@app.get("/")
def read_root():
    return {"Hello": "World"} 

# query parameter example
@app.get("/uppercase")
def read_item(word: str):
    return {"word": word.upper()}

@app.get("/fullname")
def read_fullname(first_name: str, last_name: str):
    return {"fullname": f"{first_name} {last_name}"}


@app.get("/date")
def read_date(day: int, month: int, year: int):
    return {"date": f"{day}/{month}/{year}"}

@app.get("/greet")
def read_greet(name: str):
    return {"greet": f"Hello {name}!"}

@app.get("/email")
def read_email(username: str, domain: str):
    return {"email": f"{username}@{domain}"}


@app.get("/product-full-name")
def read_product_full_name(name: str, category: str):
    return {"product_full_name": f"{name} ({category})"}


@app.get("/country-info")
def read_country_info(name: str, population: int):
    return {"country_info": f"{name} has a population of {population}."}




@app.get("/whisper")
def read_whisper(message: str):
    return {"whisper": message.lower()}


# hw 

@app.get("/custom-commit")
def read_custom_commit(repo: str, commit_hash: str):
    return {"custom_commit": f"Repository: {repo}, Commit Hash: {commit_hash}"}

@app.get("/certificate")
def read_certificate(name: str, course: str):
    return {"certificate": f"{name} has completed the {course} course."}


@app.get('/auto-reply')
def read_auto_reply(user: str, message: str):
    return {"auto_reply": f"Hello {user}, you said: {message}"}

@app.get('/secure-url')
def read_secure_url(domain: str, path: str):
    return {"secure_url": f"https://{domain}/{path}"}   


@app.get('/send-otp')
def read_send_otp(user: str, otp: int):
    return {"send_otp": f"Hello {user}, your OTP is {otp}"}


@app.get('/welcome-msg')
def read_welcome_msg(user: str):
    return {"welcome_msg": f"Welcome {user}!"}


@app.get('/farewell-msg')
def read_farewell_msg(user: str):
    return {"farewell_msg": f"Goodbye {user}!"}


@app.get('/text-to-csv')
def read_text_to_csv(text: str):
    return {"text_to_csv": f"{text.replace(' ', ',')}"}