
import requests,os


# genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# app=FastAPI()

# model=genai.GenarativeModel("models/gemini-2.0-flash")

r = requests.post(
    "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent",
    headers={"x-goog-api-key": os.getenv("GEMINI_API_KEY"), "Content-Type": "application/json"},
    json={"contents": [{"parts": [{"text": "explain agentic AI"}]}]},
)

# data=r.json()


# if "candidates" in data:
#     print(data["candidates"][0]["content"]["parts"][0]["text"])
# else:
#     print("API Error:",data)
print("status code:",r.status_code)
print("Raw Response:",r.text)
    


