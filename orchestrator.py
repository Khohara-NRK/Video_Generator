import asyncio

from agents_grp.researcher import ResearcherAgent
from agents_grp.script_writer import ScriptWriterAgent
from agents_grp.image_generator import ImageGeneratorAgent
from agents_grp.voiceover import VoiceoverAgent
from agents_grp.animator import AnimatorAgent
from agents_grp.assembler import AssemblerAgent


class VideoGeneratorOrchestrator:
    def __init__(self):
        self.researcher = ResearcherAgent()
        self.script_writer = ScriptWriterAgent()
        self.image_gen = ImageGeneratorAgent()
        self.voiceover = VoiceoverAgent()
        self.animator = AnimatorAgent()
        self.assembler = AssemblerAgent()

    async def run(self, niche: str):
        print(f"🎬 Generating video for niche: {niche}")

        research = await self.researcher.run(niche)
        self._assert_success(research, "Research")
        print(" Research done")

        script = await self.script_writer.run(niche, research.get("research_output", ""))
        self._assert_success(script, "Script writer")
        segments = script.get("segments", [])
        print(f"📝 Script written. Segments: {len(segments)}")

        voice, imgs = await asyncio.gather(
            self.voiceover.run(script.get("full_script", "")),
            self.image_gen.run(segments),
        )
        self._assert_success(voice, "Voiceover")
        self._assert_success(imgs, "Image generation")
        print("🎙️ Voice + 🖼️ Images ready")

        anim = await self.animator.run(imgs.get("images", []), voice.get("duration", 0))
        self._assert_success(anim, "Animator")
        print("🎞️ Animation done")

        final = await self.assembler.run(anim.get("segments", []), voice.get("audio_path", ""))
        self._assert_success(final, "Assembler")
        print(" Video ready:", final.get("video_path"))
        return final

    def _assert_success(self, payload: dict, stage: str) -> None:
        status = (payload or {}).get("status", "")
        if status.lower().startswith("failed"):
            raise RuntimeError(f"{stage} agent failed: {status}")
