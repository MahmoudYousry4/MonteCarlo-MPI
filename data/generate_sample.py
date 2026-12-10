import numpy as np
from PIL import Image, ImageDraw

# Create a white image
width, height = 512, 512
image = Image.new("L", (width, height), 255)
draw = ImageDraw.Draw(image)

# Draw an irregular black shape
draw.ellipse((100, 100, 350, 350), fill=0)
draw.rectangle((250, 200, 420, 400), fill=0)
draw.polygon([(100, 250), (200, 350), (50, 420)], fill=0)

# Save image
image.save("data/sample/sample_image.png")

# Save binary array: black = 1, white = 0
array = np.array(image)
binary = (array == 0).astype(np.uint8)

np.save("data/sample/sample_image.npy", binary)

print("Sample image generated successfully.")
print("Image dimensions:", binary.shape)
print("Exact black pixel count:", int(np.sum(binary)))