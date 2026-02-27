# Python Image Compressor

A simple image compression tool built with Python and PIL (Pillow). This lightweight application allows you to compress images by resizing them while maintaining quality.

## Features

- 🖼️ **Image Selection** - Choose any image file from your computer
- 📏 **Smart Resizing** - Compresses images while maintaining aspect ratio
- 💾 **Save Compressed Version** - Saves compressed image as JPG
- 🔄 **Format Conversion** - Automatically converts images to RGB format for JPG compatibility
- 🚀 **High-Quality Resampling** - Uses LANCZOS resampling for optimal quality

## Requirements

- Python 3.x
- Pillow (PIL) library

## Installation

1. Install the required dependency:
```bash
pip install Pillow
```

2. Save the script as `image_compressor.py`

## Usage

Run the application:
```bash
python image_compressor.py
```

### How It Works

1. **Select Image**: A file dialog opens to choose your image
2. **Processing**: The script automatically:
   - Converts image to RGB format (if needed)
   - Resizes the image (preserves original dimensions)
3. **Save Location**: Choose where to save the compressed image
4. **Output**: Image is saved as `[yourfilename]_compressed.JPG`

## Supported Image Formats

| Format | Support |
|--------|---------|
| JPG/JPEG | ✅ Full support |
| PNG | ✅ Converts to JPG |
| GIF | ✅ Converts to JPG |
| BMP | ✅ Converts to JPG |
| TIFF | ✅ Converts to JPG |

## Code Breakdown

```python
# Import required libraries
import PIL
from PIL import Image
from tkinter.filedialog import *

# Select input file
file_path = askopenfilename()
img = PIL.Image.open(file_path)

# Convert to RGB if necessary (for JPG compatibility)
if img.mode in ('RGBA', 'LA', 'P'):
    img = img.convert('RGB')

# Get original dimensions
myHeight, myWidth = img.size

# Resize image (maintains original size in this version)
img = img.resize((myHeight, myWidth), PIL.Image.LANCZOS)

# Save compressed version
save_path = asksaveasfilename()
img.save(save_path + "_compressed.JPG")
```

## How Compression Works

The current version compresses by:
1. **Format Conversion**: Converting to JPG format (which uses compression)
2. **Resampling**: Using LANCZOS algorithm for high-quality resizing
3. **File Size Reduction**: JPG format naturally compresses image data

## Customization Options

You can modify the script to:
- **Change output size**: Replace `(myHeight, myWidth)` with custom dimensions
- **Adjust quality**: Add quality parameter to `save()` method
- **Change output format**: Modify the file extension in the save path

### Example Modifications

```python
# Resize to specific dimensions
img = img.resize((800, 600), PIL.Image.LANCZOS)

# Adjust JPG quality (1-100, higher = better quality)
img.save(save_path + "_compressed.JPG", quality=85)

# Keep PNG format with compression
img.save(save_path + "_compressed.png", optimize=True)
```

## Use Cases

- 📱 **Mobile Photos** - Reduce size for sharing
- 🌐 **Web Images** - Optimize for faster loading
- 📧 **Email Attachments** - Compress large images
- 💾 **Storage Optimization** - Save disk space
- 🖼️ **Batch Processing** - Can be modified for multiple images

## Limitations

- Currently processes one image at a time
- Saves only as JPG format
- Maintains original dimensions (doesn't reduce size)
- No preview functionality

## Future Enhancements

Potential improvements you could add:
- [ ] Custom size input
- [ ] Quality adjustment slider
- [ ] Batch processing multiple images
- [ ] Preview before/after comparison
- [ ] File size display
- [ ] Multiple output format support
- [ ] Compression ratio display
- [ ] Progress bar for large files

## Troubleshooting

**Issue**: "Cannot write mode RGBA as JPEG"
- **Solution**: The script automatically converts to RGB mode

**Issue**: File not saving
- **Solution**: Make sure you have write permissions in the target directory

**Issue**: Image quality too low
- **Solution**: Add quality parameter to save function

## License

Free to use, modify, and distribute.

## Contributing

Feel free to enhance this tool:
- Add GUI interface
- Implement batch processing
- Add compression level controls
- Create progress indicators

## Acknowledgments

- Built with Python's Pillow library
- Uses Tkinter for file dialogs
- LANCZOS resampling for optimal image quality

---

**Note**: This is a basic image compression tool. For advanced features like custom dimensions or quality control, consider modifying the code or using professional image editing software.

*Happy Compressing!* 🗜️
