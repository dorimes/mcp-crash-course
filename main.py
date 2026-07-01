import asyncio
import os
from dotenv import load_dotenv
load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

async def main():
    print("Hello from mcp-crash-course!")
    print(OPENAI_API_KEY)


if __name__ == "__main__":
    asyncio.run(main())
