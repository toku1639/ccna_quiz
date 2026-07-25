# -*- coding: utf-8 -*-
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from ch12_overrides_data import CH12  # noqa: E402

ovr_path = ROOT / "question_overrides.json"
data = json.loads(ovr_path.read_text(encoding="utf-8"))
data["12"] = {str(k): v for k, v in CH12.items()}
ovr_path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"merged {len(CH12)} chapter 12 overrides")
