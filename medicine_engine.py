import pandas as pd
from openai import OpenAI

client = OpenAI()

db = pd.read_csv("medicine_db.csv")

def get_medicine_info(name):
    row = db[db['name'] == name]
    if not row.empty:
        return row.iloc[0].to_dict()
    return None

def simplify_text(info):
    prompt = f"""
    Explain this medicine in simple language for elderly person:

    Use: {info['use']}
    Dosage: {info['dosage']}
    Warning: {info['warning']}
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content