import qrcode
import sys
from pathlib import Path


def generate_qr(url: str, output_path: str) -> None:
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=10,
        border=4,
    )
    qr.add_data(url)
    qr.make(fit=True)

    img = qr.make_image(fill_color="black", back_color="white")
    img.save(output_path)
    print(f"Saved: {output_path}")


if __name__ == "__main__":
    url = input("Enter URL: ").strip()
    if not url:
        print("Error: URL cannot be empty.")
        sys.exit(1)

    filename = input("Save as (e.g. spray_booth.png): ").strip()
    if not filename:
        print("Error: Filename cannot be empty.")
        sys.exit(1)

    if not filename.lower().endswith(".png"):
        filename += ".png"

    output_dir = Path("output")
    output_dir.mkdir(exist_ok=True)
    output_path = output_dir / filename

    generate_qr(url, str(output_path))
