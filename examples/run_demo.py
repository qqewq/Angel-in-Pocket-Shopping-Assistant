import asyncio
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))
from src.assistant import AngelAssistant

async def main():
    config_path = Path(__file__).parent.parent / "config.yaml"
    assistant = AngelAssistant(str(config_path))
    await assistant.run()

if __name__ == "__main__":
    asyncio.run(main())
