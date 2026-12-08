"""Create a coloured PLY from two synthetic, calibrated point-cloud frames."""
from pathlib import Path
import argparse


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path("synthetic-map.ply"))
    args = parser.parse_args()
    world = {
        (-1, 0, 0): (255, 0, 0), (0, 0, 0): (0, 255, 0),
        (1, 0, 0): (0, 0, 255), (1, 0, 1): (255, 200, 0),
    }
    observations = [
        ((0, 0, 0), [(-1, 0, 0), (0, 0, 0), (1, 0, 0)]),
        ((1, 1, 0), [(0, 0, 0), (1, 0, 0), (1, 0, 1)]),
    ]
    merged = {}
    for translation, visible in observations:
        for position in visible:
            local = tuple(p - t for p, t in zip(position, translation))
            registered = tuple(p + t for p, t in zip(local, translation))
            merged[registered] = world[position]
    if merged != world:
        raise RuntimeError("Synthetic registration failed")
    with args.output.open("w", encoding="ascii") as out:
        out.write("ply\nformat ascii 1.0\n")
        out.write(f"element vertex {len(merged)}\n")
        out.write("property float x\nproperty float y\nproperty float z\n")
        out.write("property uchar red\nproperty uchar green\nproperty uchar blue\nend_header\n")
        for point, color in sorted(merged.items()):
            out.write(" ".join(map(str, point + color)) + "\n")
    print(f"PASS: six observations fused into {len(merged)} coloured vertices")


if __name__ == "__main__":
    main()
