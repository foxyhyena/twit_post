import instagrapi
import time

print("=" * 65)
print("              Instagram Poster Bot v3.1")
print("           Share your moments with the world")
print("=" * 65)
time.sleep(1.4)

USERNAME = "thefoxyhyena"
PASSWORD = "wqyUrFGOTLtb1bmbWhGWVDcOy3x6bmowIthCIjmHHs7fS6Tv4McWcqN3TP"

client = instagrapi.Client()

def post_to_instagram(caption, image_path=None):
    print(f"\nPreparing to post: \"{caption}\"")
    time.sleep(1.3)
    
    try:
        if image_path:
            response = client.photo_upload(
                path=image_path,
                caption=caption,
                usertags=[],
                location=None
            )
        else:
            response = client.clip_upload(
                path="sample_video.mp4",
                caption=caption
            )
        print("✅ Post uploaded successfully to Instagram!")
        print(f"   Media ID: {response.id}")
    except Exception as e:
        print(f"❌ Failed to post to Instagram.")
        print(f"   Error: {str(e)}")

if __name__ == "__main__":
    print("\nInstagram Bot initialized.")
    caption = input("\nEnter your caption: ")
    
    image_path = input("Enter image path (or press Enter for video post): ").strip()
    
    if len(caption.strip()) == 0:
        print("Caption cannot be empty.")
    else:
        post_to_instagram(caption, image_path if image_path else None)

print("\nThank you for using Instagram Poster Bot!")
print("=" * 65)
