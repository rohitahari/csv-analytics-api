from fastapi import FastAPI, UploadFile, File
import pandas as pd
import io

app = FastAPI()


@app.get("/")
def home():
    return {"message": "CSV Analytics API is running"}


@app.post("/analyze")
async def analyze_csv(file: UploadFile = File(...)):

    contents = await file.read()

    df = pd.read_csv(io.StringIO(contents.decode("utf-8")))

    total_rows = len(df)
    columns = list(df.columns)

    numeric_summary = df.describe().to_dict()

    return {
        "total_rows": total_rows,
        "columns": columns,
        "summary": numeric_summary
    }
