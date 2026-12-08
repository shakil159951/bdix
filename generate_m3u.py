from pathlib import Path

INPUT_FILE = Path("channels.txt")
OUTPUT_FILE = Path("playlist.m3u")

def build_m3u():
    lines = ["#EXTM3U"]
    if not INPUT_FILE.exists():
        print("channels.txt not found!")
        return

    for raw_line in INPUT_FILE.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue

        parts = [p.strip() for p in line.split("|")]
        if len(parts) < 4:
            continue

        # Order: Name | Category | Logo | URL
        name, category, logo, url = parts[0], parts[1], parts[2], parts[3]
        if not url:
            continue

        lines.append(f'#EXTINF:-1 tvg-logo="{logo}" group-title="{category}",{name}')
        lines.append(url)

    OUTPUT_FILE.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Generated {OUTPUT_FILE} with {(len(lines) - 1) // 2} channels.")

if __name__ == "__main__":
    build_m3u()
