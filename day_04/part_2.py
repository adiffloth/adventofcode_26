import numpy as np

COLORS = "roygbv"


def autocorrelation(mask: np.ndarray, fft_size: int) -> np.ndarray:
    spectrum = np.fft.rfft(mask, fft_size)
    correlation = np.fft.irfft(spectrum * spectrum.conj(), fft_size)
    return np.rint(correlation[: len(mask)]).astype(np.int64)


def minimum_instructions(barcode: str) -> int:
    length = len(barcode)
    fft_size = 1 << (2 * length - 1).bit_length()

    known = np.fromiter(
        (color != "?" for color in barcode),
        dtype=np.float64,
        count=length,
    )
    known_pairs = autocorrelation(known, fft_size)

    equal_pairs = np.zeros(length, dtype=np.int64)
    for color in COLORS:
        mask = np.fromiter(
            (candidate == color for candidate in barcode),
            dtype=np.float64,
            count=length,
        )
        equal_pairs += autocorrelation(mask, fft_size)

    conflict = known_pairs != equal_pairs
    for period in range(1, length + 1):
        if not conflict[period::period].any():
            return period

    raise AssertionError("Every non-empty barcode has a valid period")


barcode = open("day_04/0.in").read().replace("\n", "")
print(minimum_instructions(barcode))
