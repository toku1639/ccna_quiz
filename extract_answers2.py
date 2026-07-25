import re
import os

base = r"C:\Users\yh200\Downloads\ccna\ccna_quiz\ocr"


def load_range(start, end):
    lines = []
    for i in range(start, end + 1):
        p = os.path.join(base, f"{i:03d}.txt")
        if os.path.exists(p):
            for ln in open(p, encoding="utf-8"):
                lines.append(ln.rstrip("\n"))
    return lines


def extract_answers_v2(start, end, max_q=50):
    lines = load_range(start, end)
    answers = {}
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        m = re.match(r"^(\d+)\s*[\.\．]\s*$", line)
        if not m:
            m = re.match(r"^(\d+)\s*[\.\．]\s*([A-J①②③④⑤⑥⑦⑧⑨⑩].*)$", line)
        if m:
            qn = int(m.group(1))
            if qn > max_q:
                i += 1
                continue
            ans_part = m.group(2) if m.lastindex and m.lastindex >= 2 else ""
            if not ans_part:
                # look ahead up to 3 lines
                for j in range(1, 4):
                    if i + j >= len(lines):
                        break
                    nxt = lines[i + j].strip()
                    if re.match(r"^[A-J](?:\s*[\、,，]\s*[A-J])*$", nxt.replace(" ", "")):
                        ans_part = nxt
                        break
                    if re.match(r"^[A-J](?:\s*[\、,，]\s*[A-J])", nxt):
                        ans_part = nxt
                        break
                    if nxt.startswith("①") or "①" in nxt[:20]:
                        ans_part = nxt
                        break
                    if nxt and not re.match(r"^[・P\d]", nxt) and len(nxt) < 80:
                        if re.search(r"[A-J]", nxt) and not re.search(r"[ぁ-んァ-ン]", nxt):
                            ans_part = nxt
                            break
            if ans_part:
                # sub-question mapping
                if "①" in ans_part:
                    answers[qn] = ans_part
                else:
                    letters = re.findall(r"[A-J]", ans_part.replace(" ", ""))
                    if letters:
                        answers[qn] = letters
        i += 1
    return answers


ranges = [(9, 181, 197, 44), (10, 205, 213, 24), (11, 220, 229, 29), (12, 239, 253, 39)]
for ch, a0, a1, exp in ranges:
    ans = extract_answers_v2(a0, a1, exp)
    missing = [i for i in range(1, exp + 1) if i not in ans]
    print(f"Ch{ch}: found {len(ans)}/{exp}, missing: {missing}")
    for i in sorted(ans):
        v = ans[i]
        print(f"  {i}: {v}")
    print("---")
