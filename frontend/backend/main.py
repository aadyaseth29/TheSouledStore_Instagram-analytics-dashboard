from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import pandas as pd
import os

app = FastAPI()

# ✅ CORS FIX
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ✅ HOME ROUTE
@app.get("/")
def home():
    return {"message": "Backend is running"}

# ✅ POSTS API (FIXED + ROBUST + TOP 5 + SORTING)
@app.get("/posts")
def get_posts(sort_by: str = "likes"):
    file_path = os.path.join("uploads", "SOULEDSTOREanalysis.xlsx")

    df = pd.read_excel(file_path)

    # clean columns
    df.columns = df.columns.str.strip().str.lower()

    # map possible names
    df = df.rename(columns={
        "like count": "likes",
        "likes": "likes",
        "comments": "comments",
        "comment count": "comments",
        "views": "views",
        "video views": "views"
    })

    # ensure columns exist
    for col in ["likes", "comments", "views"]:
        if col not in df.columns:
            df[col] = 0

    # convert safely
    for col in ["likes", "comments", "views"]:
        df[col] = pd.to_numeric(df[col], errors="coerce").fillna(0)

    # sort
    if sort_by in df.columns:
        df = df.sort_values(by=sort_by, ascending=False)

    # top 5
    df = df.head(5)

    return df.to_dict(orient="records")