import argparse
from concurrent.futures import ProcessPoolExecutor
from functools import partial  # Added this
from pathlib import Path

from PIL import Image, ImageOps
from pillow_heif import register_heif_opener

register_heif_opener()


def convert_image(file_path, quality=85):
    """Converts a single image to JPEG."""
    try:
        file_path = Path(file_path)
        save_path = file_path.with_suffix(".jpg")

        # Avoid naming conflicts
        if save_path.exists():
            save_path = file_path.parent / f"{file_path.stem}_converted.jpg"

        with Image.open(file_path) as img:
            img = ImageOps.exif_transpose(img)

            if img.mode in ("RGBA", "P"):
                background = Image.new("RGB", img.size, (255, 255, 255))
                # Paste using alpha channel as mask
                mask = img.split()[3] if img.mode == "RGBA" else None
                background.paste(img, mask=mask)
                final_img = background
            else:
                final_img = img.convert("RGB")

            final_img.save(save_path, "JPEG", quality=quality, optimize=True)

        return f"Successfully converted: {file_path.name} -> {save_path.name}"
    except Exception as e:
        return f"Error converting {file_path.name}: {e}"


def main():
    parser = argparse.ArgumentParser(description="Professional Image Converter")
    parser.add_argument(
        "directory", type=str, help="Path to the folder containing images"
    )
    parser.add_argument(
        "-q", "--quality", type=int, default=85, help="JPEG quality (1-95)"
    )
    args = parser.parse_args()

    target_dir = Path(args.directory)
    if not target_dir.is_dir():
        print(f"Error: {target_dir} is not a valid directory.")
        return

    files = [f for f in target_dir.iterdir() if f.suffix.lower() in (".png", ".heic")]

    if not files:
        print("No PNG or HEIC files found.")
        return

    print(f"Starting conversion of {len(files)} files at {args.quality}% quality...")

    # We use 'partial' to bake the quality setting into the function call
    convert_with_quality = partial(convert_image, quality=args.quality)

    with ProcessPoolExecutor() as executor:
        results = list(executor.map(convert_with_quality, files))

    for result in results:
        print(result)


if __name__ == "__main__":
    main()
