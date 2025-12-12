import pytest
import asyncio
from src.services.processor import HighPerformanceProcessor

@pytest.mark.asyncio
async def test_processor():
    processor = HighPerformanceProcessor()
    result = await processor.process_concurrently(["item1"])
    assert result[0]["status"] == "fast_processed"
# Processor tests
