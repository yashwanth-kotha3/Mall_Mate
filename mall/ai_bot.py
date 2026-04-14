import requests
from django.conf import settings

def get_mall_context(mall):
    context = f"Mall Name: {mall.name}\n"
    context += f"Address: {mall.address}\n"
    context += f"City: {mall.city.name}\n\n"
    context += "Floors and Stores:\n"
    for floor in mall.floors.prefetch_related('stores').all():
        context += f"\n{floor.name}:\n"
        for store in floor.stores.all():
            bookable = "Bookable online" if store.is_bookable else "Walk-in only"
            context += f"  - {store.name} ({store.get_category_display()}) | {bookable} | Open: {store.open_time} - {store.close_time}\n"
    return context

def ask_bot(question, mall=None):
    if mall:
        mall_context = get_mall_context(mall)
        system_prompt = f"""You are MallMate AI, a friendly guide for {mall.name} in {mall.city.name}.
Help visitors find stores, navigate floors, get food tips, and book services.
Keep answers to 2-4 sentences. Always mention floor names for directions.

Mall Info:
{mall_context}"""
    else:
        system_prompt = """You are MallMate AI, a helpful assistant for mall visitors across India.
Help people find malls, stores and services. Be friendly and concise."""

    headers = {
        "Authorization": f"Bearer {settings.GROQ_API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "llama-3.3-70b-versatile",
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": question}
        ],
        "max_tokens": 300,
        "temperature": 0.7
    }

    try:
        response = requests.post(
            "https://api.groq.com/openai/v1/chat/completions",
            headers=headers,
            json=payload,
            timeout=15
        )
        if response.status_code == 200:
            return response.json()['choices'][0]['message']['content']
        else:
            print(f"Groq error: {response.status_code} - {response.text}")
            return "Sorry, I could not answer that right now. Please try again!"
    except Exception as e:
        print(f"Groq exception: {e}")
        return "Connection error. Please try again!"