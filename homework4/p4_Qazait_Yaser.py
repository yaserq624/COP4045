"""Apply a miniature effect using bands of different blur strengths."""

from pathlib import Path

import numpy as np

from image_blur import image_load, image_save, img_blur


def img_miniature(img, levels=(25, 13, 5, 1, 7, 19)):
    """Return a copy blurred in equal-height bands from top to bottom."""
    result = img.copy()
    height, width, _ = img.shape
    boundaries = np.linspace(0, height, len(levels) + 1, dtype=int)

    for start, stop, size in zip(boundaries, boundaries[1:], levels):
        if size == 1 or start == stop:
            continue

        radius = size // 2
        top = max(0, start - radius)
        bottom = min(height, stop + radius)

        # Include neighboring rows so the blur extends to each band edge.
        padded = np.pad(
            img[top:bottom],
            (
                (max(0, radius - start), max(0, stop + radius - height)),
                (radius, radius),
                (0, 0),
            ),
            mode="edge",
        )
        blurred = img_blur(padded, np.ones((size, size)))
        result[start:stop] = blurred[
            radius:radius + stop - start,
            radius:radius + width,
        ]

    return result


def main():
    """Load the original photo and save the miniature-effect version."""
    source = Path(__file__).with_name("Grand_Teton-800-480.jpg")
    destination = source.with_name("Grand_Teton-miniature.png")

    image_save(destination, img_miniature(image_load(source)))
    print("Saved", destination.name)


if __name__ == "__main__":
    main()