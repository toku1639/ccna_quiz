import re
import pathlib
import json

ocr = pathlib.Path(r"C:\Users\yh200\Downloads\ccna\ccna_quiz\ocr")


def compact(t: str) -> str:
    return re.sub(
        r"([\u3040-\u30ff\u4e00-\u9fffA-Za-z0-9/\(\),\.\-①②③④⑤⑥⑦⑧⑨⑩])\s+(?=[\u3040-\u30ff\u4e00-\u9fffA-Za-z0-9/\(\),\.\-①②③④⑤⑥⑦⑧⑨⑩])",
        r"\1",
        t,
    )


def extract_answers(start: int, end: int) -> dict:
    answers = {}
    for i in range(start, end + 1):
        p = ocr / f"{i:03d}.txt"
        if not p.exists():
            continue
        t = compact(p.read_text(encoding="utf-8"))
        # 1. A, B  /  1.A  /  1．B,C
        for m in re.finditer(
            r"(?:^|[\n\r])\s*(\d{1,2})\s*[\.．]\s*([A-J](?:\s*[,，、]\s*[A-J]){0,10})",
            t,
        ):
            num = int(m.group(1))
            letters = re.findall(r"[A-J]", m.group(2))
            if num not in answers and letters:
                answers[num] = letters
        # ordered: 3. E→B→J or ①D ②C
        for m in re.finditer(
            r"(?:^|[\n\r])\s*(\d{1,2})\s*[\.．]\s*((?:[A-J]\s*[→\->]+\s*)+[A-J])",
            t,
        ):
            num = int(m.group(1))
            letters = re.findall(r"[A-J]", m.group(2))
            if letters:
                answers[num] = letters
    return answers


# maps from chapter_map approximate answer ranges
ranges = {
    1: (8, 16),
    2: (27, 49),
    3: (60, 75),
    4: (88, 105),
    5: (113, 127),
    6: (131, 135),
    7: (140, 147),
    8: (157, 173),
    9: (183, 199),
    10: (205, 214),
    11: (220, 230),
    12: (243, 254),
    13: (258, 271),
    14: (280, 293),
    15: (299, 311),
    16: (320, 338),
}

out = {}
for ch, (a, b) in ranges.items():
    ans = extract_answers(a, b)
    out[str(ch)] = {str(k): v for k, v in sorted(ans.items())}
    print(f"Ch{ch}: {len(ans)} answer keys")

path = pathlib.Path(r"C:\Users\yh200\Downloads\ccna\ccna_quiz\data\answer_keys_ocr.json")
path.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
print("wrote", path)
# verify ch1 vs known
print("Ch1 sample:", out.get("1"))
