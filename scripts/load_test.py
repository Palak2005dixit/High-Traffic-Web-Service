import asyncio
import aiohttp

async def test_load():
    async with aiohttp.ClientSession() as session:
        tasks = []
        for i in range(100):
            tasks.append(session.get(f"http://localhost:8080/process?item=item{i}"))
        responses = await asyncio.gather(*tasks)
        print(f"Completed {len(responses)} requests")

if __name__ == "__main__":
    asyncio.run(test_load())
# Load test script
