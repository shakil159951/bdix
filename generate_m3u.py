from pathlib import Path
import sys

OUTPUT_FILE = Path("playlist.m3u")

def find_input_file():
    # প্রথমে channels.txt (যেকোনো কেসে) খুঁজবে
    for p in Path(".").glob("*.txt"):
        if p.name.lower() == "channels.txt":
            return p
    # না পেলে রিপোজিটরির প্রথম .txt ফাইলটি নেবে
    txt_files = list(Path(".").glob("*.txt"))
    return txt_files[0] if txt_files else None

def build_m3u():
    input_file = find_input_file()
    if not input_file:
        print("ERROR: কোনো .txt ফাইল পাওয়া যায়নি! রুটে থাকা ফাইলগুলো হলো:", [p.name for p in Path(".").iterdir()])
        sys.exit(1)

    print(f"Using input file: {input_file.name}")
    lines = ["#EXTM3U"]

    for raw_line in input_file.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue

        parts = [p.strip() for p in line.split("|")]
        if len(parts) < 4:
            continue

        name, category, logo, url = parts[0], parts[1], parts[2], parts[3]
        if not url:
            continue

        lines.append(f'#EXTINF:-1 tvg-logo="{logo}" group-title="{category}",{name}')
        lines.append(url)

    OUTPUT_FILE.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"SUCCESS: Generated {OUTPUT_FILE} with {(len(lines) - 1) // 2} channels.")

if __name__ == "__main__":
    build_m3u()
