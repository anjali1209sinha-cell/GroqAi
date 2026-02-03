import os
import requests
from dotenv import load_dotenv

load_dotenv()

TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")

print("\n🏏 Sports Reporter Bot\n")


def get_match_report(query):
    url = "https://api.tavily.com/search"

    payload = {
        "api_key": TAVILY_API_KEY,
        "query": f"{query} cricket match result and summary",
        "search_depth": "advanced",
        "include_answer": True,
        "max_results": 5
    }

    try:
        response = requests.post(url, json=payload)

        if response.status_code != 200:
            return "API Error. Try again later."

        data = response.json()

        if data.get("answer"):
            return data["answer"]

        elif data.get("results"):
            summary = ""
            for r in data["results"]:
                summary += f"\n👉 {r['title']}\n{r['content'][:200]}...\n"
            return summary

        return "No match data found."

    except Exception as e:
        return f"Error: {e}"


match_query = input("Enter Match or Team: ")

report = get_match_report(match_query)

print("\n📊 Match Report:\n")
print(report)
