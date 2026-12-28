import argparse
import os

from PIL import Image
from pillow_heif import register_heif_opener

register_heif_opener()

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

HEIC_SUFFIX = ".heic"
JPEG_SUFFIX = ".jpeg"

def main():
    parser = argparse.ArgumentParser(    )
    parser.add_argument('heic_dir', help='Directory containing HEIC images')
    parser.add_argument('website_base_dir', help='Base directory of the website')
    args = parser.parse_args()

    output_dir_fullsize = os.path.join(args.website_base_dir, "static", "img", "works")
    if not os.path.exists(output_dir_fullsize):
        os.makedirs(output_dir_fullsize)

    output_dir_thumbnails = os.path.join(output_dir_fullsize, "thumbnails")
    if not os.path.exists(output_dir_thumbnails):
        os.makedirs(output_dir_thumbnails)

    for filename in os.listdir(args.heic_dir):
        if filename.lower().endswith(HEIC_SUFFIX):
            filename_bare = filename[:-len(HEIC_SUFFIX)]
            heic_path = os.path.join(args.heic_dir, filename)
            jpeg_path = os.path.join(output_dir_fullsize, filename_bare + JPEG_SUFFIX)
            if not os.path.exists(jpeg_path):
                with Image.open(heic_path) as image:
                    image = image.convert("RGB")
                    image.save(jpeg_path, "JPEG", quality=90)
                    print(f"Converted {filename} to JPEG and saved to {jpeg_path}")
                    image.thumbnail((300, 300))
                    thumbnail_path = (
                        os.path.join(output_dir_thumbnails, filename_bare + "_tn" + JPEG_SUFFIX))
                    image.save(thumbnail_path, "JPEG", quality=80)
                    print(f"Created thumbnail for {filename} and saved to {thumbnail_path}")
            else:
                print(f"File {jpeg_path} already exists. Skipping.")

if __name__ == "__main__":
    main()