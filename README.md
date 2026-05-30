# Pixel Rearranger Pro

A creative image-processing application that rearranges pixels from a source image to recreate the brightness structure of a target image without changing any pixel colors.

## Core Concept

> **Pixels may move, but their colours must not change.**

The source image provides the pixels, the target image provides the brightness map, and the output is a rearranged version of the source that visually resembles the target.

## How It Works

1. Upload a source image
2. App calculates brightness for each pixel using luminance formula: `0.299R + 0.587G + 0.114B`
3. Source pixels are sorted by brightness (darkest → brightest)
4. Target positions are sorted by brightness (darkest → brightest)
5. Pixels are mapped based on brightness rank
6. Watch as pixels animate to their new positions

## Features

- **Pixel-perfect preservation**: Output contains exact same RGB values as source, only rearranged
- **Smooth animation**: Watch pixels travel from original to target positions with easing
- **Aspect ratio preservation**: Maintains correct proportions for non-square images
- **Automatic orientation fix**: Handles EXIF data for correctly oriented images
- **Dark theme UI**: Modern, clean interface with intuitive controls

## Technology Stack

- **Python** - Core language
- **Tkinter** - GUI framework
- **Pillow/PIL** - Image processing
- **NumPy** - Array manipulation and sorting algorithms
- **ImageOps** - EXIF orientation handling

## Installation

1. Clone this repository:
```bash
git clone https://github.com/yourusername/pixel-rearranger-pro.git
cd pixel-rearranger-pro
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

Run the application:
```bash
python app.py
```

### Steps:
1. Click "📁 Upload Image" to select your source image
2. Click "✨ Rearrange" to start the pixel rearrangement
3. Watch the animation as pixels move to their new positions
4. Click "🔄 New Image" to start over with a different image

## Requirements

- Python 3.7+
- Pillow
- NumPy
- Tkinter (usually included with Python)

## File Structure

```
pixel_rearranger_pro/
├── app.py              # Main application
├── target.JPG          # Fixed target image
├── requirements.txt    # Python dependencies
├── README.md          # This file
├── .gitignore         # Git ignore rules
└── prd.md             # Product requirements document
```

## Algorithm Details

The application uses brightness-ranked pixel rearrangement:

1. Load source and target images
2. Resize to processing dimensions (80px max on longest side)
3. Convert to NumPy arrays and flatten to 1D pixel lists
4. Calculate luminance for each pixel
5. Sort source pixels by brightness
6. Sort target positions by brightness
7. Map darkest source pixels to darkest target positions
8. Reshape output array back to image dimensions
9. Animate the transition with smooth easing

## Supported Image Formats

- PNG
- JPG/JPEG
- WEBP

## Future Enhancements

Potential features for future versions:
- Custom target image upload
- Tile mode (move pixel blocks instead of individual pixels)
- Export animation as GIF/video
- Multiple brightness calculation methods
- Before-and-after comparison slider

## License

This project is open source and available under the MIT License.

## Credits

Created as a creative coding portfolio project demonstrating algorithmic art, image processing, and sorting algorithms.

---
**Pixel Rearranger Pro** - Where pixels move, but colours stay the same.
