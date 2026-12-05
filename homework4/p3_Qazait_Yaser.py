"""Animate a color photograph fading to grayscale and back."""

from pathlib import Path

import matplotlib.animation as animation
import matplotlib.pyplot as plt
import numpy as np


def image_load(filename):
    """Load an RGB photograph."""
    return plt.imread(filename)


def convert_bw(img):
    """Return a grayscale image with three equal RGB channels."""
    averages = np.mean(img, axis=2, keepdims=True).astype(np.uint8)
    return np.broadcast_to(averages, img.shape).copy()


def image_gen(filename, steps=30):
    """Yield frames that fade from color to grayscale and back."""
    color = image_load(filename)
    gray = convert_bw(color)
    frames = [
        (color * (1.0 - weight) + gray * weight).astype(np.uint8)
        for weight in np.linspace(0.0, 1.0, steps)
    ]

    while True:
        yield from frames
        yield from frames[-2:0:-1]


def main():
    """Display the repeating transition."""
    filename = Path(__file__).with_name("florida-keys-800-480.jpg")
    frames = image_gen(filename)

    fig, ax = plt.subplots()
    photo = ax.imshow(next(frames), interpolation="none")
    ax.set_title("Color to grayscale")
    ax.set_axis_off()

    def update_frame(_frame_number):
        photo.set_data(next(frames))
        return (photo,)

    movie = animation.FuncAnimation(
        fig, update_frame, interval=60, blit=True, cache_frame_data=False
    )
    plt.show()
    return movie


if __name__ == "__main__":
    main()