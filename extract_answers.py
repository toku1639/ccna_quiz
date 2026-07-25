import re
import os

base = r"C:\Users\yh200\Downloads\ccna\ccna_quiz\ocr"


def extract_answers(start, end, max_q=50):
    text = ""
    for i in range(start, end + 1):
        p = os.path.join(base, f"{i:03d}.txt")
        if os.path.exists(p):
            text += open(p, encoding="utf-8").read() + "\n"
    answers = {}
    for m in re.finditer(
        r"(?:^|\n)\s*(\d+)\s*[\.\．]\s*\n\s*([A-J](?:\s*[\、,，]\s*[A-J])*)", text
    ):
        qn = int(m.group(1))
        ans = re.findall(r"[A-J]", m.group(2))
        if ans and qn <= max_q:
            answers[qn] = ans
    for m in re.finditer(
        r"(?:^|\n)\s*(\d+)\s*[\.\．]\s*([A-J](?:\s*[\、,，]\s*[A-J])*)", text
    ):
        qn = int(m.group(1))
        ans = re.findall(r"[A-J]", m.group(2))
        if ans and qn <= max_q and qn not in answers:
            answers[qn] = ans
    return answers


ranges = [(9, 181, 197, 44), (10, 205, 213, 24), (11, 220, 229, 29), (12, 239, 253, 39)]
for ch, a0, a1, exp in ranges:
    ans = extract_answers(a0, a1, exp)
    missing = [i for i in range(1, exp + 1) if i not in ans]
    print(f"Ch{ch}: found {len(ans)}/{exp}, missing: {missing}")
    for i in sorted(ans):
        print(f"  {i}: {''.join(ans[i]) if len(ans[i])==1 else ans[i]}")
    print("---")
