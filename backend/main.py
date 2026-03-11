from fastapi import FastAPI, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
import pandas as pd
import io
from ai_service import generate_summary
from email_service import send_email

app = FastAPI()

# 🔹 Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {"message": "Sales Insight Automator API Running"}


@app.post("/upload")
async def upload_file(file: UploadFile = File(...), email: str = Form(...)):

    try:
        contents = await file.read()
        filename = file.filename.lower()

        # Read file
        if filename.endswith(".csv"):
            df = pd.read_csv(io.StringIO(contents.decode("utf-8")))

        elif filename.endswith(".xlsx"):
            df = pd.read_excel(io.BytesIO(contents))

        else:
            return {"error": "Only CSV or XLSX files supported"}

        # Generate AI summary
        summary = generate_summary(df.head(50).to_string())

        # Send email
        send_email(email, summary)

        return {
            "message": "File processed successfully",
            "rows": len(df),
            "email": email,
            "summary": summary
        }

    except Exception as e:
        return {"error": str(e)}