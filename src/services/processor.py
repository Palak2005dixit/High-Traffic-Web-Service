import asyncio

class HighPerformanceProcessor:
    async def process_item(self, item: str):
        # Simulate heavy work
        await asyncio.sleep(0.1)
        return item.upper()
