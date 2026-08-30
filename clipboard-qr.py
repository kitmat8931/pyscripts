# /// script
# requires-python = ">=3.14"
# dependencies = [
#     "pillow>=12.3.0",
#     "pyperclip>=1.11.0",
#     "qrcode>=8.2",
# ]
# ///

import qrcode
import pyperclip
import subprocess


def main() -> None:
    data = pyperclip.paste()
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_M,
        box_size=10,
        border=4,
    )

    qr.add_data(data)
    qr.make(fit=True)

    img = qr.make_image(fill_color="black", back_color="white")
    img.save("/tmp/qrcode.png")

    subprocess.run(
        ["kitty", "+kitten", "icat", "--align", "center", "/tmp/qrcode.png"], check=True
    )
    input()


if __name__ == "__main__":
    main()
