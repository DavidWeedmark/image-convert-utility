# Image Conversion Utility

This is my first Python project using libraries. It's designed to batch-convert **HEIC** and **PNG** images to **JPEG** format. This tool leverages the `Pillow` library and `pillow-heif` for high-performance processing, making it ideal for managing large artistic portfolios or preparing datasets for local AI model testing. Image quality can be adjusted as needed.

## 🚀 Features
* **Format Support:** Seamlessly handles Apple's HEIC format and standard PNGs.
* **Smart Overwrite Protection:** Automatically appends `_converted` to filenames if a JPEG already exists.
* **Visual Integrity:** Automatically corrects image orientation using EXIF metadata.
* **Optimized Output:** Converts to RGB with a default quality of 85.

## 🛠 Prerequisites
Ensure you have Python 3.x installed. Install the required dependencies:

pip install Pillow pillow-heif

## 📂 Usage

## Get Help

To see all available options, run:
python jpg_convert.py -h

## Basic Conversion (Default 85% Quality)

type in Terminal: python jpg_convert.py [path]

(Drag and drop your folder into the terminal to get the path, for example:
python jpg_convert.py ~/Documents/MySketches


## To Adjust Quality (e.g., 60% for web/low-res)

use -q 60 tag, eg:
python jpg_convert.py ~/Documents/MySketches -q 60

## 📝 Technical Notes
Transparency: As JPEGs do not support alpha channels, PNG transparency will be flattened.
