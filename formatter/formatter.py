import os
import subprocess


def format_for_tiktok(
    clip_paths: list[str],
    output_dir: str = "tiktok_ready",
    width: int = 1080,
    height: int = 1920,
    fps: int = 30,
) -> list[str]:
    if not clip_paths:
        print("No clips to format for TikTok.")
        return []

    os.makedirs(output_dir, exist_ok=True)
    formatted_clips: list[str] = []

    vf_filter = (
        f"scale={width}:{height}:force_original_aspect_ratio=decrease,"
        f"pad={width}:{height}:(ow-iw)/2:(oh-ih)/2:black,"
        f"fps={fps}"
    )

    for index, clip_path in enumerate(clip_paths):
        if not os.path.exists(clip_path):
            print(f"Skipping missing clip: {clip_path}")
            continue

        base_name = os.path.basename(clip_path)
        out_path = os.path.join(output_dir, f"tiktok_{index:03d}_{base_name}")

        command = [
            "ffmpeg",
            "-y",
            "-i", clip_path,
            "-vf", vf_filter,
            "-c:v", "libx264",
            "-preset", "fast",
            "-crf", "23",
            "-c:a", "aac",
            "-b:a", "128k",
            "-movflags", "+faststart",
            out_path,
        ]

        try:
            subprocess.run(
                command,
                check=True,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )
            formatted_clips.append(out_path)
            print(f"Formatted for TikTok: {out_path}")
        except Exception as error:
            print(f"Formatting failed for {clip_path}: {error}")

    return formatted_clips
