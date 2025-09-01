import asyncio
from typing import List, Dict, Any
import json

from services.index import process_data
async def main():

    try:
        with open('data.json', 'r') as file:
            print("Loading JSON data from 'data.json'...")
            data = json.load(file)
            results = await process_data(data)
        print("Successfully loaded JSON data:")
        # print(results)
    except FileNotFoundError:
        print("Error: The file 'data.json' was not found.")
    except json.JSONDecodeError:
        print("Error: The file does not contain valid JSON.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    asyncio.run(main())