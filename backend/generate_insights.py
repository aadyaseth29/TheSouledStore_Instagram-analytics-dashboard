import pandas as pd
import json
from langchain_ollama import ChatOllama

# Load Ollama model
llm = ChatOllama(model="phi3")

# Read Excel file
df = pd.read_excel("uploads/SOULEDSTOREanalysis.xlsx")

# Select useful columns
posts = df[[
    "caption",
    "likesCount",
    "commentsCount",
    "videoViewCount"
]]

# -----------------------------
# TOP 5 POSTS BY LIKES
# -----------------------------
top_likes = posts.sort_values(
    by="likesCount",
    ascending=False
).head(5)

# -----------------------------
# TOP 5 POSTS BY COMMENTS
# -----------------------------
top_comments = posts.sort_values(
    by="commentsCount",
    ascending=False
).head(5)

# -----------------------------
# TOP 5 POSTS BY VIDEO VIEWS
# -----------------------------
top_views = posts.sort_values(
    by="videoViewCount",
    ascending=False
).head(5)

# Final JSON structure
final_results = {
    "top_liked_posts": [],
    "top_commented_posts": [],
    "top_viewed_posts": []
}

# -----------------------------------
# FUNCTION TO GENERATE AI INSIGHTS
# -----------------------------------
def generate_insight(row):

    caption = str(row["caption"])

    prompt = f"""
    You are a social media analyst.

    Analyze this Instagram post.

    Caption:
    {caption}

    Likes:
    {row['likesCount']}

    Comments:
    {row['commentsCount']}

    Video Views:
    {row['videoViewCount']}

    Return ONLY valid JSON.

    Output format:

    {{
        "caption_theme": "",
        "sentiment": "",
        "target_audience": "",
        "engagement_prediction": "",
        "recommendation": ""
    }}
    """

    response = llm.invoke(prompt)

    print("\nAI RESPONSE:")
    print(response.content)

    try:

        # Clean markdown if model adds it
        cleaned_response = response.content.strip()

        if cleaned_response.startswith("```json"):
            cleaned_response = cleaned_response[7:]

        if cleaned_response.endswith("```"):
            cleaned_response = cleaned_response[:-3]

        cleaned_response = cleaned_response.strip()

        print("\nCLEANED RESPONSE:")
        print(cleaned_response)

        # Convert to Python dictionary
        insight = json.loads(cleaned_response)

        # Add analytics data
        insight["likes"] = int(row["likesCount"])
        insight["comments"] = int(row["commentsCount"])
        insight["video_views"] = int(row["videoViewCount"])

        return insight

    except Exception as e:

        print("Invalid JSON")
        print(e)

        return None

# -----------------------------------
# GENERATE FOR TOP LIKED POSTS
# -----------------------------------
print("\nGenerating Top Liked Posts Insights...\n")

for index, row in top_likes.iterrows():

    insight = generate_insight(row)

    if insight:
        final_results["top_liked_posts"].append(insight)

# -----------------------------------
# GENERATE FOR TOP COMMENTED POSTS
# -----------------------------------
print("\nGenerating Top Commented Posts Insights...\n")

for index, row in top_comments.iterrows():

    insight = generate_insight(row)

    if insight:
        final_results["top_commented_posts"].append(insight)

# -----------------------------------
# GENERATE FOR TOP VIEWED POSTS
# -----------------------------------
print("\nGenerating Top Viewed Posts Insights...\n")

for index, row in top_views.iterrows():

    insight = generate_insight(row)

    if insight:
        final_results["top_viewed_posts"].append(insight)

# -----------------------------------
# SAVE JSON FILE
# -----------------------------------
with open("insights.json", "w") as f:
    json.dump(final_results, f, indent=4)

print("\nInsights generated successfully!")

# Debug
print("\nFINAL RESULTS:")
print(json.dumps(final_results, indent=4))