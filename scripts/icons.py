from PIL import Image, ImageDraw, ImageFont

from scripts import constants


def create_ico():
    print("Generating ICO's")

    # make 256 img
    size = 256
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    # bg
    draw.rounded_rectangle(
        (0, 0, size - 1, size - 1),
        radius=51,
        fill="#111827",
    )

    # font
    try:
        font = ImageFont.truetype("arialbd.ttf", 133)
    except OSError:
        font = ImageFont.load_default()

    # text
    text = "JR"
    bbox = draw.textbbox((0, 0), text, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]

    x = (size - text_width) / 2 - bbox[0]
    y = (size - text_height) / 2 - bbox[1]

    draw.text((x, y), text, font=font, fill="#ffffff")

    # export
    icon_sizes = [
        (16, 16),
        (32, 32),
        (48, 48),
        (64, 64),
        (128, 128),
        (256, 256),
    ]

    constants.DEST_PATH.mkdir(parents=True, exist_ok=True)

    img.save(
        constants.DEST_PATH / "favicon.ico",
        format="ICO",
        sizes=icon_sizes,
    )

    print("Finished Generating")
