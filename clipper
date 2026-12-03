import os
import subprocess


def create_short_clips(
    video_path: str,
    output_dir: str = "clips",
    segment_seconds: int = 30,
) -> list[str]:
    if not video_path or not os.path.exists(video_path):
        print("No valid source video to clip.")
        return []

    os.makedirs(output_dir, exist_ok=True)
    output_pattern = os.path.join(output_dir, "clip_%03d.mp4")

    command = [
        "ffmpeg",
        "-y",
        "-i", video_path,
        "-c", "copy",
        "-map", "0",
        "-f", "segment",
        "-segment_time", str(segment_seconds),
        "-reset_timestamps", "1",
        output_pattern,
    ]

    try:
        subprocess.run(command, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        clips = sorted(
            os.path.join(output_dir, name)
            for name in os.listdir(output_dir)
            if name.endswith(".mp4")
        )
        print(f"Created {len(clips)} short clips in '{output_dir}'.")
        return clips
    except Exception as error:
        print("Clipping failed:", error)
        return []
