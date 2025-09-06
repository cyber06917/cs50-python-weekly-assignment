import argparse
import sys
from PIL import Image, ImageOps

try:

    if len(sys.argv) != 3:
        if len(sys.argv) < 3:
            print("Too few command-line arguments")
        else:
            print("Too many command-line arguments")
        sys.exit(1)



    parser = argparse.ArgumentParser()

    #arguments
    parser.add_argument('input_img')
    parser.add_argument('output_img')

    args = parser.parse_args()


    # Extract extensions without the dot and make them lowercase
    input_ext = args.input_img.lower().rsplit(".", 1)[-1]
    output_ext = args.output_img.lower().rsplit(".", 1)[-1]

    if input_ext != output_ext:
        sys.exit(1)

    if not args.input_img.lower().endswith((".jpg", ".jpeg", ".png")):
        sys.exit(1)


    im = Image.open(args.input_img)

    # Load the overlay image (PNG with transparency)
    overlay = Image.open("shirt.png").convert("RGBA")

    resize = overlay.size

    modify_image = ImageOps.fit(im, resize, bleed=0.0, centering=(0.5, 0.5))


    print(overlay.size)
    print(im.size)
    # Paste overlay onto background with transparency
    modify_image.paste(overlay, (0, 0), overlay)

    modify_image.save(args.output_img)


except(FileNotFoundError):
    sys.exit(1)


