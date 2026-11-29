from PIL import Image

# Create a new white image
width, height = 300, 250
white_image = Image.new('RGB', (width, height), 'white')

# Save the image
white_image.save('white_image.jpg')
