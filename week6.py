import os
import requests_oauthlib
from urllib.parse import urlparse
from datetime import datetime

def fetch_image():
    print("🌍 Welcome to the Ubuntu Image Fetcher!")
    image_url = input("🔗 Enter the image URL: ").strip()

    # Create directory if it doesn't exist
    save_dir = "Fetched_Images"
    os.makedirs(save_dir, exist_ok=True)

    # Validate URL
    if not image_url.startswith(("http://", "https://")):
        print("❌ Please enter a valid URL starting with http:// or https://")
        return

    try:
        # Send HTTP request
        response = requests.get(image_url, timeout=10)
        response.raise_for_status()  # Check for HTTP errors

        # Try to extract filename from URL
        parsed_url = urlparse(image_url)
        filename = os.path.basename(parsed_url.path)

        # If no filename found, generate one
        if not filename:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"image_{timestamp}.jpg"

        # Full file path
        file_path = os.path.join(save_dir, filename)

        # Save image in binary mode
        with open(file_path, "wb") as f:
            f.write(response.content)

        print(f"✅ Image successfully fetched and saved as '{file_path}'")

    except requests.exceptions.MissingSchema:
        print("❌ Invalid URL. Please make sure you entered a proper image link.")
    except requests.exceptions.ConnectionError:
        print("🌐 Connection error: Please check your internet connection.")
    except requests.exceptions.Timeout:
        print("⌛ Request timed out. Try again later.")
    except requests.exceptions.HTTPError as e:
        print(f"⚠️ HTTP error occurred: {e}")
    except Exception as e:
        print(f"⚠️ An unexpected error occurred: {e}")


if __name__ == "__main__":
    fetch_image()
