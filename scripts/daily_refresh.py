#!/usr/bin/env python3
"""
Daily AI Arsenal & Growth Hub updater for QuadPulse.
Uses Python stdlib only (no pip install needed).
Set GEMINI_API_KEY as a GitHub Repository Secret to enable AI-curated daily additions.
"""
import datetime
import json
import os
import urllib.request

API_KEY = os.environ.get("GEMINI_API_KEY", "").strip()
TODAY = datetime.date.today().isoformat()


def call_gemini(prompt: str) -> dict:
    url = (
        "https://generativelanguage.googleapis.com/v1beta/models/"
        f"gemini-2.5-flash:generateContent?key={API_KEY}"
    )
    payload = {
        "contents": [{"parts": [{"text": prompt}]}],
        "generationConfig": {"responseMimeType": "application/json"},
    }
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    text = data["candidates"][0]["content"]["parts"][0]["text"]
    return json.loads(text)


def main():
    if not API_KEY:
        print("GEMINI_API_KEY not set — skipping AI generation (add it in GitHub Repo Secrets).")
        return

    with open("ai-tools.json", "r", encoding="utf-8") as f:
        ai_tools = json.load(f)
    with open("growth-picks.json", "r", encoding="utf-8") as f:
        growth_picks = json.load(f)

    existing_ai = [t["name"] for t in ai_tools]
    existing_gr = [g["title"] for g in growth_picks]

    prompt = f"""
Today is {TODAY}. Return a strict JSON object with two keys: "ai_tool" and "growth_pick".

1. "ai_tool": Pick 1 genuinely useful, real AI tool NOT in {existing_ai}.
Schema:
{{
  "id": "tool-{TODAY}",
  "name": "string",
  "category": "string",
  "pricing": "Free | Freemium | Paid",
  "personas": ["students" | "developers" | "creators" | "founders" | "freelancers"],
  "useCase": "1-sentence practical use case",
  "pros": ["short advantage 1", "short advantage 2", "short advantage 3"],
  "url": "https://official-site.com",
  "coupon": "",
  "sponsored": false,
  "dateAdded": "{TODAY}"
}}

2. "growth_pick": Pick 1 real, high-value book, podcast, or YouTube creator (alternating Indian and Global creators) NOT in {existing_gr}.
Schema:
{{
  "id": "gr-{TODAY}",
  "title": "string",
  "author": "string",
  "category": "mental | fitness | financial | psychological | career",
  "type": "Book | Podcast | YouTube",
  "region": "indian | global",
  "takeaway": "1-sentence actionable takeaway",
  "url": "https://valid-link.com",
  "affiliateTag": "Daily Pick"
}}
"""
    result = call_gemini(prompt)

    new_tool = result.get("ai_tool")
    if isinstance(new_tool, dict) and new_tool.get("name") and new_tool["name"] not in existing_ai:
        ai_tools.insert(0, new_tool)
        ai_tools = ai_tools[:30]
        with open("ai-tools.json", "w", encoding="utf-8") as f:
            json.dump(ai_tools, f, indent=2)
        print("Added daily AI tool:", new_tool["name"])

    new_pick = result.get("growth_pick")
    if isinstance(new_pick, dict) and new_pick.get("title") and new_pick["title"] not in existing_gr:
        growth_picks.insert(0, new_pick)
        growth_picks = growth_picks[:30]
        with open("growth-picks.json", "w", encoding="utf-8") as f:
            json.dump(growth_picks, f, indent=2)
        print("Added daily Growth pick:", new_pick["title"])


if __name__ == "__main__":
    main()
