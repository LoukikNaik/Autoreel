from pathlib import Path
from moviepy.editor import ImageClip, AudioFileClip, concatenate_videoclips, CompositeAudioClip
from moviepy.video.fx.all import fadein, fadeout
from ..state import ReelState
from ..utils import ensure_run_dir, seconds

def apply_fx(clip: ImageClip, entrance: str | None, exit_: str | None, dur: float) -> ImageClip:
    f = min(0.6, dur * 0.15)
    if entrance in {"fade_in", "fadein"}:
        clip = fadein(clip, f)
    if exit_ in {"fade_out", "fadeout"}:
        clip = fadeout(clip, f)
    return clip

def video_assembler_agent(state: ReelState) -> dict:
    """Agent 4: Assemble video from script + assets."""
    run_dir = ensure_run_dir(state)
    script = state["script"]
    scenes = script.get("scenes", [])
    images = state.get("images", [])
    audio_path = state.get("audio_path")

    clips = []
    for idx, sc in enumerate(scenes):
        start, end = sc.get("start", 0), sc.get("end", 3)
        dur = seconds(end - start)
        img_path = images[min(idx, len(images)-1)]
        clip = ImageClip(img_path).set_duration(dur)
        anim = sc.get("animation", {}) or {}
        clip = apply_fx(clip, anim.get("entrance"), anim.get("exit"), dur)
        clips.append(clip)

    video = concatenate_videoclips(clips, method="compose")
    narration = AudioFileClip(audio_path)
    final_dur = min(video.duration, narration.duration)
    video = video.set_audio(CompositeAudioClip([narration.set_duration(final_dur)])).set_duration(final_dur)

    out_video = run_dir / "final_reel.mp4"
    video.write_videofile(
        str(out_video),
        fps=30,
        codec="libx264",
        audio_codec="aac",
        temp_audiofile=str(run_dir / "temp_audio.m4a"),
        remove_temp=True,
        threads=4,
        verbose=False,
        logger=None,
    )
    return {"video_path": str(out_video)}
