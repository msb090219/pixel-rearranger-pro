# The Ultimate Pixel Rearranger 2000

## Product Requirements Document

## 1. Project Overview

**The Ultimate Pixel Rearranger 2000** is a Python-based image-processing application that takes a source image and rearranges its existing pixels to recreate the brightness structure of a target image.

The central constraint of the project is that the pixels themselves do not change colour. Instead, the program physically moves each pixel to a new position based on brightness matching. Darker pixels from the source image are moved into darker areas of the target image, while brighter pixels are moved into brighter areas of the target image.

In simple terms:

> The source image provides the pixels.
> The target image provides the brightness map.
> The output is a rearranged version of the source image that visually resembles the target.

This makes the project a mixture of computational art, image processing, sorting algorithms, and visual reconstruction.

---

## 2. Problem Statement

Most image filters modify an image by changing colours, contrast, saturation, sharpness, or style. However, this project explores a more constrained and algorithmically interesting idea: creating a new image without recolouring or generating new pixels.

The problem this app solves is:

> How can an image be transformed into another recognisable image using only the original pixels from the source image?

This creates a visually engaging result while demonstrating important programming concepts such as:

* pixel manipulation
* image arrays
* brightness calculation
* sorting algorithms
* data transformation
* one-to-one mapping
* algorithmic art

---

## 3. Product Goal

The main goal is to create a working application that allows a user to upload a source image and generate a new output image where the source image's pixels have been rearranged according to the brightness pattern of a fixed target image.

The final output should:

* use only the source image's original pixels
* preserve the original pixel colours
* rearrange pixels based on brightness
* visually resemble the target image from a distance
* be downloadable as an image file

---

## 4. Core Principle

The most important rule of the project is:

> **Pixels may move, but their colours must not change.**

This means the app should not:

* recolour pixels
* blend pixels
* generate new colours
* apply filters that alter RGB values
* directly copy target image colours

The target image should only influence where source pixels are placed.

---

## 5. Target Users

### Primary Users

The main users are people interested in creative image manipulation, including:

* students
* programmers
* digital artists
* design students
* creative coders
* people interested in computational art

### Secondary Users

The app may also be useful for:

* teachers demonstrating pixel-based image processing
* students learning NumPy or Pillow
* people creating experimental graphics
* users wanting unusual profile pictures, posters, or digital artwork

---

## 6. User Stories

### Main User Story

As a user, I want to upload a source image so that the app can rearrange its pixels to recreate a target image using brightness only.

### Additional User Stories

As a user, I want to preview the source, target, and output images so that I can compare the transformation.

As a user, I want to choose the output resolution so that I can balance quality and processing speed.

As a user, I want to download the final image so that I can save or share the result.

As a user, I want the app to clearly explain that pixel colours are preserved so that I understand the purpose of the project.

---

## 7. MVP Scope

The first version should focus on building the core algorithm and a simple interface.

### MVP Features

1. User can upload a source image.
2. App uses a fixed target image.
3. Source and target images are resized to the same dimensions.
4. App calculates brightness for every source pixel.
5. App calculates brightness for every target pixel.
6. App sorts source pixels by brightness.
7. App sorts target positions by brightness.
8. App places source pixels into target positions based on brightness rank.
9. App displays the source image, target image, and output image.
10. User can download the output image.

### Not Included in MVP

The MVP will not include:

* user accounts
* image galleries
* AI image generation
* colour-changing filters
* video export
* animation export
* cloud storage
* custom target uploads
* complex editing tools

These can be added later if the core project works well.

---

## 8. Recommended Technology Stack

### MVP Stack

The recommended stack is:

```text
Python
Pillow
NumPy
Streamlit
```

### Why Python?

Python is suitable because it is readable, beginner-friendly, and has strong image-processing libraries.

### Why Pillow?

Pillow can handle:

* opening image files
* converting image formats
* resizing images
* saving output images

### Why NumPy?

NumPy is useful because images can be represented as arrays. This makes pixel-level calculations much faster and cleaner than manually looping through every pixel.

### Why Streamlit?

Streamlit allows the project to quickly become an interactive web app without requiring a separate frontend framework.

---

## 9. Future Technology Stack

If the app becomes more advanced, it could later use:

```text
Frontend: React or Next.js
Backend: FastAPI or Flask
Image Processing: Pillow, NumPy, OpenCV
Storage: Supabase or Firebase
Deployment: Vercel, Render, Railway, or Streamlit Community Cloud
```

However, this is unnecessary for the first version.

The best MVP stack is:

```text
Python + Pillow + NumPy + Streamlit
```

---

## 10. Image Processing Concept

The app uses two images:

### Source Image

The source image provides the actual pixels used in the final output.

The source image's colours remain unchanged.

### Target Image

The target image provides the brightness structure.

The target image's colours are not copied into the output.

Only its light and dark areas matter.

---

## 11. Brightness Calculation

Each pixel has three colour values:

```text
R = red
G = green
B = blue
```

A simple brightness formula would be:

```text
brightness = (R + G + B) / 3
```

However, this is not ideal because the human eye is more sensitive to green than red, and more sensitive to red than blue.

The better formula is luminance:

```text
brightness = 0.299R + 0.587G + 0.114B
```

This should be the default brightness formula for the app.

---

## 12. Core Algorithm

The core algorithm is a brightness-ranked pixel rearrangement.

### Step-by-Step Algorithm

1. Load the source image.
2. Load the target image.
3. Convert both images to RGB.
4. Resize both images to the same dimensions.
5. Convert the source image into a NumPy array.
6. Convert the target image into a NumPy array.
7. Flatten the source image into a one-dimensional list of pixels.
8. Flatten the target image into a one-dimensional list of pixel positions.
9. Calculate brightness for every source pixel.
10. Calculate brightness for every target pixel.
11. Sort the source pixels from darkest to brightest.
12. Sort the target positions from darkest to brightest.
13. Place the darkest source pixels into the darkest target positions.
14. Place the brightest source pixels into the brightest target positions.
15. Reshape the output pixels back into an image.
16. Display and save the output.

---

## 13. Algorithm Example

Imagine the source image contains four pixels:

```text
A = dark red, brightness 20
B = blue, brightness 80
C = yellow, brightness 220
D = white, brightness 255
```

The target image has four positions:

```text
Position 1 = brightness 250
Position 2 = brightness 30
Position 3 = brightness 90
Position 4 = brightness 210
```

The app sorts both lists by brightness.

Source pixels sorted:

```text
A, B, C, D
```

Target positions sorted:

```text
Position 2, Position 3, Position 4, Position 1
```

The app then assigns:

```text
A → Position 2
B → Position 3
C → Position 4
D → Position 1
```

The output now has the source image's original colours, but arranged to match the target image's brightness pattern.

---

## 14. Functional Requirements

### FR1: Upload Source Image

The user must be able to upload a source image.

Supported formats:

```text
PNG
JPG
JPEG
WEBP
```

The uploaded image should be converted to RGB before processing.

---

### FR2: Fixed Target Image

The app should use a pre-existing target image stored in the project files.

For example:

```text
target.png
```

The target image should be shown to the user before generation.

---

### FR3: Image Resizing

The source and target images must be resized to the same dimensions before processing.

Recommended MVP sizes:

```text
256 x 256
512 x 512
768 x 768
```

The default should be:

```text
512 x 512
```

---

### FR4: Brightness Calculation

The app must calculate brightness using the luminance formula:

```text
brightness = 0.299R + 0.587G + 0.114B
```

---

### FR5: Source Pixel Sorting

The app must sort all source pixels from darkest to brightest based on luminance.

---

### FR6: Target Position Sorting

The app must sort all target positions from darkest to brightest based on luminance.

---

### FR7: Pixel Rearrangement

The app must place each source pixel into a target position based on brightness rank.

Each source pixel must be used once.

No source pixel should be duplicated or deleted.

---

### FR8: Output Display

The app must display:

* the uploaded source image
* the fixed target image
* the generated output image

---

### FR9: Output Download

The user must be able to download the final output as a PNG file.

Recommended filename:

```text
ultimate_pixel_rearranger_2000_output.png
```

---

## 15. Non-Functional Requirements

### Performance

The app should process a 512 x 512 image within a reasonable time on a typical laptop.

A 512 x 512 image contains:

```text
512 × 512 = 262,144 pixels
```

This is manageable with NumPy sorting.

### Usability

The app should be simple and clear.

The user should not need technical knowledge to use it.

The interface should have:

* clear upload instructions
* a visible target image
* a generate button
* a preview of the output
* a download button

### Reliability

The app should handle:

* large images
* non-square images
* transparent PNGs
* grayscale images
* unsupported files
* failed uploads

### Visual Quality

The output does not need to perfectly recreate the target, but it should clearly reflect the target's brightness pattern from a distance.

---

## 16. User Interface Requirements

The MVP interface should be simple.

Suggested layout:

```text
-------------------------------------------------
The Ultimate Pixel Rearranger 2000
Rebuild a target image using only rearranged pixels.
-------------------------------------------------

[Target Image Preview]

[Upload Source Image]

[Output Size Selector]

[Generate Button]

[Source Image] [Target Image] [Output Image]

[Download Output]
```

The interface should also include a short explanation:

> This app does not recolour your image. It rearranges the original pixels based on brightness so that they resemble the target image.

---

## 17. MVP Settings

The MVP should include only a few settings.

### Output Size

Options:

```text
256 x 256
512 x 512
768 x 768
```

### Processing Mode

For the MVP, only one mode is required:

```text
Pixel brightness rearrangement
```

### Target Image

For the MVP, the target image is fixed.

---

## 18. Future Settings

Later versions could include:

### Tile Size

```text
1 px
2 px
4 px
8 px
16 px
```

### Brightness Formula

```text
Luminance
Average RGB
Red channel only
Green channel only
Blue channel only
```

### Target Contrast

```text
Normal
High contrast
Soft contrast
```

### Output Mode

```text
Pure pixel mode
Tile mode
Animated mode
```

---

## 19. Project File Structure

Recommended MVP structure:

```text
ultimate-pixel-rearranger-2000/
│
├── app.py
├── target.png
├── requirements.txt
├── README.md
└── outputs/
```

---

## 20. Requirements File

The `requirements.txt` file should contain:

```text
streamlit
pillow
numpy
```

---

## 21. Pseudocode

```python
load source image
load target image

convert source image to RGB
convert target image to RGB

resize source image
resize target image

turn source image into pixel array
turn target image into pixel array

flatten source pixel array
flatten target pixel array

calculate brightness for each source pixel
calculate brightness for each target pixel

sort source pixels by brightness
sort target positions by brightness

create empty output pixel array

for each brightness rank:
    place source pixel into matching target position

reshape output array into image
show output image
allow user to download output image
```

---

## 22. Prototype Algorithm Code

```python
from PIL import Image
import numpy as np


def calculate_luminance(pixels):
    r = pixels[:, 0]
    g = pixels[:, 1]
    b = pixels[:, 2]
    return 0.299 * r + 0.587 * g + 0.114 * b


def rearrange_pixels_by_brightness(source_img, target_img, size=(512, 512)):
    source = source_img.convert("RGB").resize(size)
    target = target_img.convert("RGB").resize(size)

    source_array = np.array(source)
    target_array = np.array(target)

    height, width, channels = source_array.shape

    source_pixels = source_array.reshape(-1, 3)
    target_pixels = target_array.reshape(-1, 3)

    source_brightness = calculate_luminance(source_pixels)
    target_brightness = calculate_luminance(target_pixels)

    source_order = np.argsort(source_brightness)
    target_order = np.argsort(target_brightness)

    output_pixels = np.zeros_like(source_pixels)
    output_pixels[target_order] = source_pixels[source_order]

    output_array = output_pixels.reshape(height, width, 3)

    return Image.fromarray(output_array.astype(np.uint8))
```

---

## 23. Basic Streamlit App Structure

```python
import streamlit as st
from PIL import Image
from io import BytesIO

from image_processing import rearrange_pixels_by_brightness

st.title("The Ultimate Pixel Rearranger 2000")

st.write(
    "Upload a source image and rearrange its original pixels to recreate "
    "the brightness structure of the target image."
)

uploaded_file = st.file_uploader(
    "Upload source image",
    type=["png", "jpg", "jpeg", "webp"]
)

target_img = Image.open("target.png")

st.subheader("Target Image")
st.image(target_img)

size_option = st.selectbox(
    "Output size",
    ["256 x 256", "512 x 512", "768 x 768"]
)

size_map = {
    "256 x 256": (256, 256),
    "512 x 512": (512, 512),
    "768 x 768": (768, 768),
}

if uploaded_file is not None:
    source_img = Image.open(uploaded_file)

    st.subheader("Source Image")
    st.image(source_img)

    if st.button("Generate Rearranged Image"):
        output = rearrange_pixels_by_brightness(
            source_img,
            target_img,
            size=size_map[size_option]
        )

        st.subheader("Output Image")
        st.image(output)

        buffer = BytesIO()
        output.save(buffer, format="PNG")

        st.download_button(
            label="Download Output",
            data=buffer.getvalue(),
            file_name="ultimate_pixel_rearranger_2000_output.png",
            mime="image/png"
        )
```

---

## 24. Edge Cases

### Different Image Sizes

Problem:

The source and target images may have different dimensions.

Solution:

Resize both images to the selected output size.

---

### Transparent Images

Problem:

PNG images may contain an alpha channel.

Solution:

Convert all uploaded images to RGB before processing.

---

### Very Large Images

Problem:

Large images may slow down the app.

Solution:

Resize images before processing and set a reasonable maximum output size.

---

### Low-Contrast Source Image

Problem:

If the source image has limited brightness variation, the target may not be very recognisable.

Solution:

Display a note recommending high-contrast source images for better results.

---

### Low-Contrast Target Image

Problem:

If the target image has weak contrast, the output may lack a clear structure.

Solution:

Use a high-contrast target image for the MVP.

---

## 25. Testing Plan

### Test 1: Basic JPG Upload

Input:

```text
Standard JPG source image
Fixed target image
```

Expected result:

```text
The app generates an output image successfully.
```

---

### Test 2: PNG Upload

Input:

```text
PNG source image
Fixed target image
```

Expected result:

```text
The app converts the image to RGB and generates an output.
```

---

### Test 3: Different Dimensions

Input:

```text
Source image: 1920 x 1080
Target image: 512 x 512
```

Expected result:

```text
Both images are resized and processed successfully.
```

---

### Test 4: Pixel Preservation

Input:

```text
Small test image with known RGB values
```

Expected result:

```text
The output contains the same RGB values as the source image, only rearranged.
```

---

### Test 5: Low-Contrast Source Image

Input:

```text
Source image with mostly similar brightness values
```

Expected result:

```text
The app generates an output, but the target may be less visible.
```

---

### Test 6: High-Contrast Target Image

Input:

```text
Target image with strong dark and light regions
```

Expected result:

```text
The output clearly resembles the target from a distance.
```

---

## 26. Acceptance Criteria

The MVP is complete when:

* the app runs successfully
* the user can upload a source image
* the app loads a fixed target image
* both images are resized correctly
* brightness is calculated using luminance
* source pixels are sorted by brightness
* target positions are sorted by brightness
* the output uses the source image's original colours
* each source pixel is used once
* the output resembles the target brightness structure
* the output image can be downloaded

---

## 27. Risks and Mitigation

### Risk 1: Output Looks Too Noisy

Pure pixel-level rearrangement may create a noisy image.

Mitigation:

Add tile mode in a later version.

---

### Risk 2: Target Image Is Not Recognisable

The output depends on the source image's available brightness distribution.

Mitigation:

Use a strong, high-contrast target image and recommend high-contrast source images.

---

### Risk 3: Users Misunderstand the App

Users may think the app changes colours or applies a filter.

Mitigation:

Clearly explain that the app only rearranges pixels and does not recolour them.

---

### Risk 4: Processing Large Images Is Slow

Sorting millions of pixels may slow down the app.

Mitigation:

Use 512 x 512 as the default output size and limit maximum resolution in the MVP.

---

## 28. Future Enhancements

### Custom Target Upload

Allow users to upload their own target image instead of using a fixed one.

### Tile Mode

Move blocks of pixels instead of individual pixels. This may produce a more mosaic-like and visually coherent result.

### Animation Mode

Show pixels moving from their original positions to their final positions.

### Purity Verification

Add a feature that confirms the output image uses exactly the same RGB values as the source image.

### Multiple Brightness Modes

Allow users to choose different brightness calculation methods.

### Gallery Export

Allow users to save multiple outputs and compare results.

### Before-and-After Slider

Add a visual slider to compare the source, target, and output images.

---

## 29. Development Milestones

### Milestone 1: Core Algorithm

Build a Python script that:

* loads a source image
* loads a target image
* rearranges source pixels by brightness
* saves the output image

### Milestone 2: Basic Streamlit Interface

Create an app that:

* allows source image upload
* displays the target image
* generates the output
* displays the output

### Milestone 3: Download Feature

Add the ability to download the final image as a PNG.

### Milestone 4: Error Handling

Handle invalid uploads, transparent images, large files, and unexpected image modes.

### Milestone 5: Visual Improvements

Improve the layout, add explanations, and make the interface more polished.

### Milestone 6: Optional Advanced Modes

Add tile mode, custom target upload, or animation if time allows.

---

## 30. Final MVP Definition

The MVP of **The Ultimate Pixel Rearranger 2000** is a Python Streamlit app where the user uploads a source image, the app rearranges that image's original pixels according to the brightness structure of a fixed target image, and the user can preview and download the generated result.

The app's defining technical and creative constraint is:

> The colours do not change. Only the pixel positions change.

This makes the project simple enough to build, but conceptually distinctive enough to become an impressive creative coding portfolio project.
