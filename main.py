import asyncio
import sys

from orchestrator import VideoGeneratorOrchestrator


def _read_niche_from_user() -> str:
    if len(sys.argv) > 1:
        return " ".join(sys.argv[1:]).strip()
    try:
        provided = input("Enter the niche for this 30s video: ").strip()
        if provided:
            return provided
    except EOFError:
        pass
    return "motivational stories"


async def main():
    print("==========================================")
    print(" Multi-Agent Video Generator (Groq + HF + Brave)")
    print("==========================================\n")

    niche = _read_niche_from_user()
    orchestrator = VideoGeneratorOrchestrator()
    result = await orchestrator.run(niche)
    print("\n Completed! Video saved at:", result.get("video_path"))


if __name__ == "__main__":
    asyncio.run(main())
