import os
import requests
from urllib.parse import urlparse
from datetime import datetime

def fetch_image():
    # Prompt user for image URL
    url = input("Enter the image URL: ").strip()

    # Create directory for fetched images
    directory = "Fetched_Images"
    os.makedirs(directory, exist_ok=True)

    try:
        # Send HTTP request to fetch image
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # Raise HTTPError for bad responses

        # Try extracting filename from URL
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        # If no valid filename, generate one using timestamp
        if not filename:
            filename = f"image_{datetime.now().strftime('%Y%m%d_%H%M%S')}.jpg"

        # Full file path
        file_path = os.path.join(directory, filename)

        # Save image in binary mode
        with open(file_path, "wb") as f:
            f.write(response.content)

        print(f"✅ Image successfully downloaded and saved as: {file_path}")

    except requests.exceptions.MissingSchema:
        print("❌ Invalid URL format. Please include 'http://' or 'https://'.")
    except requests.exceptions.ConnectionError:
        print("❌ Network error. Please check your connection.")
    except requests.exceptions.Timeout:
        print("❌ Request timed out. Try again later.")
    except requests.exceptions.HTTPError as e:
        print(f"❌ HTTP Error: {e}")
    except Exception as e:
        print(f"❌ An unexpected error occurred: {e}")

if __name__ == "__main__":
    fetch_image()
