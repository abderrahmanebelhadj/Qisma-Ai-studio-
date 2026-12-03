from clipper import create_short_clips
from intake import collect_video


def main():
    print("QISMA AI STUDIO")
    print("Starting AI Team...")

    video_path = collect_video()
    if not video_path:
        print("Workflow stopped: video collection failed.")
        return

    clips = create_short_clips(video_path, segment_seconds=30)
    print("Generated clips:", clips)
    print("Workflow finished.")


if __name__ == "__main-__":
    main()
