# The Ultimate Pixel Rearranger 2000

## Project Overview

A Python-based image-processing application that rearranges pixels from a source image to recreate the brightness structure of a target image **without changing any pixel colours**.

**Core Principle:** Pixels may move, but their colours must not change.

## Technology Stack

- **Language:** Python
- **Image Processing:** Pillow, NumPy
- **Web Framework:** Streamlit
- **Dependencies:** streamlit, pillow, numpy

## Project Structure

```
ultimate-pixel-rearranger-2000/
├── app.py              # Main Streamlit application
├── target.png          # Fixed target image
├── requirements.txt    # Python dependencies
├── README.md          # User documentation
└── outputs/           # Generated output images
```

## Core Algorithm

The app uses brightness-ranked pixel rearrangement:

1. Load source and target images
2. Convert both to RGB and resize to same dimensions
3. Convert to NumPy arrays and flatten to 1D pixel lists
4. Calculate brightness for each pixel using luminance formula: `0.299R + 0.587G + 0.114B`
5. Sort source pixels by brightness (darkest to brightest)
6. Sort target positions by brightness (darkest to brightest)
7. Map darkest source pixels to darkest target positions
8. Reshape output array back to image dimensions

## Key Constraints

- **Never recolour pixels** - only rearrange existing source pixels
- Each source pixel must be used exactly once
- Target image only provides brightness map, not colours
- Output size defaults to 512x512 (options: 256x256, 512x512, 768x768)

## Functional Requirements

- FR1: User uploads source image (PNG, JPG, JPEG, WEBP)
- FR2: App uses fixed target image (target.png)
- FR3: Images resized to same dimensions
- FR4: Brightness calculated using luminance formula
- FR5-7: Source pixels sorted and mapped to target positions by brightness
- FR8: Display source, target, and output images
- FR9: Download output as PNG

## Development Guidelines

### When Adding Features
- Preserve the core constraint: colours never change
- Consider performance impact on large images (NumPy optimization preferred)
- Maintain clear explanation that this is pixel rearrangement, not filtering

### Edge Cases to Handle
- Different image sizes → resize both
- Transparent PNGs → convert to RGB
- Very large images → resize before processing
- Low-contrast source images → display note about contrast

### Testing Priorities
1. Basic JPG/PNG upload works
2. Different image dimensions handled correctly
3. Output contains exact same RGB values as source (only rearranged)
4. High-contrast target produces recognisable output

## Future Enhancements (Out of MVP Scope)

- Custom target image upload
- Tile mode (move pixel blocks instead of individual pixels)
- Animation mode showing pixel movement
- Multiple brightness calculation methods
- Before-and-after comparison slider

## Common Tasks

### Run the app
```bash
streamlit run app.py
```

### Install dependencies
```bash
pip install -r requirements.txt
```

### Add new brightness formula
Modify `calculate_luminance()` in image processing module, ensure it remains a scalar value per pixel for sorting.

### Change output size options
Update the size selector in app.py and ensure the size_map dictionary reflects available options.
