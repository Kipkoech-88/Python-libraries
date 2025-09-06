import requests, os, hashlib
from urllib.parse import urlparse

def fetch_images(urls):
    seen_hashes = set()
    os.makedirs("Fetched_Images", exist_ok=True)

    for url in urls:
        if not url: continue
        print(f"\n Trying: {url}")
        try:
            r = requests.get(url, timeout=10)
            r.raise_for_status()
            ctype = r.headers.get("Content-Type", "")
            if not ctype.startswith("image/"):
                print(f"✗ Not an image: {ctype}")
                continue
            size = int(r.headers.get("Content-Length", 0)) / 1024**2
            if size > 5:
                print(f"✗ Too big: {size:.2f} MB (limit: 5 MB)")
                continue
            hash_ = hashlib.sha256(r.content).hexdigest()
            if hash_ in seen_hashes:
                print("✗ Already downloaded. Skipping.")
                continue
            seen_hashes.add(hash_)
            name = os.path.basename(urlparse(url).path) or f"image_{hash_[:8]}.jpg"
            path = os.path.join("Fetched_Images", name)
            with open(path, 'wb') as f: f.write(r.content)
            print(f"✓ Saved: {name} → {path}")
        except Exception as e:
            print(f"✗ Error: {e}")

def main():
    print("Ubuntu Image Fetcher")
    print("Mindfully fetching images from the web.\n")
    urls = input(" Enter image URLs (comma-separated):\n").split(",")
    fetch_images([u.strip() for u in urls])
    print("\n Done. Connection strengthened. Community enriched.")

if __name__ == "__main__":
    main()


