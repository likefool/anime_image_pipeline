from pathlib import Path

from PIL import Image


def open_image(path: str | Path) -> Image.Image:
    """Open an image file and return a PIL Image."""
    return Image.open(path)


def save_image(img: Image.Image, path: str | Path) -> None:
    """Save a PIL Image to *path*, creating parent directories as needed."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    img.save(path)
