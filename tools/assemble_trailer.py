"""Assemble rights-cleared local shot clips, using an explicit timing manifest."""
import argparse
import json
from pathlib import Path
import subprocess
import tempfile


def run(*args):
    subprocess.run(args, check=True)


def duration(path):
    value = subprocess.check_output([
        "ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1", str(path)
    ], text=True)
    return float(value.strip())


def validate(manifest):
    shots = manifest["shots"]
    if not shots or len({s["id"] for s in shots}) != len(shots):
        raise ValueError("Shot IDs must be unique; at least one is required")
    if any(not isinstance(s["seconds"], int) or s["seconds"] <= 0 for s in shots):
        raise ValueError("Each duration must be a positive integer")
    if sum(s["seconds"] for s in shots) != manifest["duration_seconds"]:
        raise ValueError("Shot durations must sum to planned trailer duration")
    if any(Path(s["file"]).name != s["file"] for s in shots):
        raise ValueError("Each file must be a simple filename")
    return shots


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--manifest", type=Path, required=True)
    ap.add_argument("--clips", type=Path, required=True)
    ap.add_argument("--output", type=Path, required=True)
    ap.add_argument("--audio", type=Path)
    args = ap.parse_args()
    manifest = json.loads(args.manifest.read_text(encoding="utf-8"))
    shots = validate(manifest)
    for shot in shots:
        clip = args.clips / shot["file"]
        if not clip.is_file():
            ap.error(f"Missing clip: {clip}")
        if duration(clip) < shot["seconds"]:
            ap.error(f"Clip is shorter than planned: {clip}")
    if args.audio is not None and duration(args.audio) < manifest["duration_seconds"]:
        ap.error("Approved audio mix is shorter than planned trailer")
    if args.output.exists():
        ap.error("Output already exists; choose another output filename")
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as temp:
        temp = Path(temp)
        segments = []
        for i, shot in enumerate(shots):
            out = temp / f"{i:03}.mp4"
            run("ffmpeg", "-nostdin", "-v", "error", "-i", str(args.clips / shot["file"]),
                "-t", str(shot["seconds"]), "-map", "0:v:0", "-an", "-vf",
                "fps=24,scale=1280:720:force_original_aspect_ratio=decrease,"
                "pad=1280:720:(ow-iw)/2:(oh-ih)/2,setsar=1",
                "-c:v", "libx264", "-pix_fmt", "yuv420p", str(out))
            segments.append(f"file '{out.name}'")
        listing = temp / "concat.txt"
        listing.write_text("\n".join(segments) + "\n", encoding="utf-8")
        joined = temp / "visuals.mp4"
        run("ffmpeg", "-nostdin", "-v", "error", "-f", "concat", "-safe", "1",
            "-i", str(listing), "-c", "copy", str(joined))
        if args.audio:
            run("ffmpeg", "-nostdin", "-v", "error", "-i", str(joined), "-i", str(args.audio),
                "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-c:a", "aac",
                "-t", str(manifest["duration_seconds"]), "-movflags", "+faststart", str(args.output))
        else:
            run("ffmpeg", "-nostdin", "-v", "error", "-i", str(joined), "-c", "copy",
                "-movflags", "+faststart", str(args.output))
    print(f"Created {args.output}")


if __name__ == "__main__":
    main()
