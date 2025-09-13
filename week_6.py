import requests
import os
from urllib.parse import urlparse

def fetch_image(url):
    """
    Fetches an image from the provided URL and saves it to Fetched_Images directory.
    Handles errors gracefully.
    """
    try:
        # Create directory if it doesn't exist
        os.makedirs("Fetched_Images", exist_ok=True)

        # Send HTTP request to fetch the image
        headers = {"User-Agent": "UbuntuImageFetcher/1.0"}  # polite user agent
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()  # Raise exception for bad status codes

        # Extract filename from URL or generate one
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)
        if not filename or '.' not in filename:
            filename = "downloaded_image.jpg"

        # Check if file already exists to prevent duplicates
        filepath = os.path.join("Fetched_Images", filename)
        if os.path.exists(filepath):
            print(f"⚠ Skipping download. {filename} already exists.")
            return

        # Save the image in binary mode
        with open(filepath, 'wb') as f:
            f.write(response.content)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error: {e}")
    except Exception as e:
        print(f"✗ An error occurred: {e}")

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    # Ask user for one or more URLs
    urls_input = input("Please enter image URLs (separated by commas): ")
    urls = [url.strip() for url in urls_input.split(",") if url.strip()]

    for url in urls:
        fetch_image(url)

    print("\nConnection strengthened. Community enriched.")

if __name__ == "__main__":
    main()
