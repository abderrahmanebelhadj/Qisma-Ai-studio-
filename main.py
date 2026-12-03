from clipper import create_short_clips
from formatter import format_for_tiktok
from intake import collect_video


def main():
    print("QISMA AI STUDIO")
    print("Starting AI Team...")

    video_path = collect_video()
    if not video_path:
        print("Workflow stopped: video collection failed.")
        return

    clips = create_short_clips(video_path, segment_seconds=30)
    if not clips:
        print("Workflow stopped: no clips created.")
        return

    tiktok_clips = format_for_tiktok(clips)
    print("TikTok-ready clips:", tiktok_clips)
    print("Workflow finished.")

if __name__ == "__main-__":
    main()
