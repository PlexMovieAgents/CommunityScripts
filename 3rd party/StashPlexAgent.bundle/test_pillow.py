from PIL import Image, ImageDraw, ImageFont
import textwrap

def draw_text(image, position, area_width, area_height, text, font_path):
    draw = ImageDraw.Draw(image)
    max_font_size = 100  # start with a very large font size
    min_font_size = 14
    font_size = max_font_size
    wrapped_text = text
    font = ImageFont.truetype(font_path, font_size)

    # Reduce the font size until the text fits the width
    while font.getsize(wrapped_text)[0]/5 > area_width and font_size > min_font_size:
        print(font.getsize(wrapped_text)[0])
        # Reduce font size by 1
        font_size -= 1
        font = ImageFont.truetype(font_path, font_size)
        # Re-wrap text
        wrapped_text = textwrap.fill(text, width=area_width // font_size * 3)
        print(wrapped_text)

    print(font_size)

    # Check if text height is larger than area height
    while font.getsize_multiline(wrapped_text)[1] > area_height and font_size > min_font_size:
        # Reduce font size by 1
        font_size -= 1
        font = ImageFont.truetype(font_path, font_size)
        # Re-wrap text
        wrapped_text = textwrap.fill(text, width=area_width // font_size)

    # Draw the text on the image
    draw.text(position, wrapped_text, font=font, fill='black')

# Load an image
image = Image.open('white_image.jpg')

# Define the text to be drawn
text = "This is a long text that needs to be wrapped and auto-sized to fit a certain area."

# Define the area to fill with text
position = (0, 0)  # Top-left position of the text area
area_width = 150     # Width of the text area
area_height = 150    # Height of the text area

# Path to a font file
font_path = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'

# Draw the text
draw_text(image, position, area_width, area_height, text, font_path)

# Save the modified image
image.save('auto_wrapped_text_image.jpg')

