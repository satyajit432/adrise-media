from PIL import Image
import os

# Load the image
image_path = r"d:\code\adrise-media\static\images\logo.png"
image = Image.open(image_path)

# Convert to RGBA if not already
if image.mode != 'RGBA':
    image = image.convert('RGBA')

# Get image data
data = image.getdata()

# Create new data with transparent background
new_data = []
for item in data:
    # If pixel is white or light gray, make it transparent
    # Checking if RGB values are high (light colors)
    if item[0] > 240 and item[1] > 240 and item[2] > 240:
        new_data.append((item[0], item[1], item[2], 0))  # Transparent
    else:
        new_data.append(item)

# Update image data
image.putdata(new_data)

# Save the image with transparent background
image.save(image_path, "PNG")

print("✅ Background removed successfully!")
print(f"✅ Logo saved: {image_path}")
print("✅ Format: PNG with transparency")
