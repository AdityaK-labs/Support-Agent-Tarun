import asyncio
import os
import traceback
from openai import OpenAI
from inference import call_api_model, API_BASE_URL, API_KEY

async def test():
    client = OpenAI(base_url=API_BASE_URL, api_key=API_KEY)
    try:
        call_api_model({}, client, 'Give me some JSON')
    except Exception as e:
        with open('error.txt', 'w') as f:
            f.write(traceback.format_exc())

asyncio.run(test())
