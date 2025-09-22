import requests
import os
import hashlib
from urllib.parse import urlparse
from pathlib import Path

def get_filename_from_url(url):
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)
    if not filename or '.' not in filename:
        return "downloaded_image.jpg"
    return filename

def is_duplicate_image(image_content, directory):
    new_image_hash = hashlib.md5(image_content).hexdigest()
    for file in Path(directory).glob("*"):
        if file.is_file():
            with open(file, "rb") as f:
                existing_hash = hashlib.md5(f.read()).hexdigest()
                if new_image_hash == existing_hash:
                    return True
    return False

def download_image(url, save_dir):
    try:
        headers = {
            "User-Agent": "UbuntuImageFetcher/1.0",
            "Accept": "image/*"
        }
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()

        content_type = response.headers.get("Content-Type", "")
        if not content_type.startswith("image/"):
            print(f"✗ Not an image: Content-Type = {content_type}")
            return

        filename = get_filename_from_url(url)
        filepath = os.path.join(save_dir, filename)

        if is_duplicate_image(response.content, save_dir):
            print(f"✓ Duplicate image skipped: {filename}")
            return

        with open(filepath, "wb") as f:
            f.write(response.content)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error: {e}")
    except Exception as e:
        print(f"✗ Unexpected error: {e}")

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    urls_input = input("Please enter one or more image URLs (separated by spaces or newlines):\n")
    urls = [url.strip() for url in urls_input.split() if url.strip()]

    if not urls:
        print("✗ No valid URLs provided.")
        return

    save_dir = "Fetched_Images"
    os.makedirs(save_dir, exist_ok=True)

    for url in urls:
        print(f"\nFetching from: {url}")
        download_image(url, save_dir)

    print("\nConnection strengthened. Community enriched.")

if __name__ == "__main__":
    main()
