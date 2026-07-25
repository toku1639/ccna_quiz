# CCNA解答キー監査

優先章 8・11・12・14・15 を解答ページ（`chapter_map.json` の `aStart`〜`aEnd`）と照合した。修正は18問。

## 修正

- Chapter 11 Q3: `CD` → `D` — 解答画像221（フローラベル）
- Chapter 11 Q11: `C` → `E` — 解答画像224（ユニークローカル）
- Chapter 11 Q12: `AB` → `D` — 解答画像224（EUI-64）
- Chapter 11 Q13: `BC` → `D` — 解答画像224（MAC間へFFFEを挿入）
- Chapter 11 Q15: `A` → `C` — 解答画像225（FF00::/8）
- Chapter 11 Q17: `D` → `A` — 解答画像225（近隣探索）
- Chapter 11 Q20: `BC` → `D` — 解答画像226（RIPng）
- Chapter 11 Q21: `AB` → `C` — 解答画像226（ipv6 unicast-routing）
- Chapter 11 Q24: `CD` → `C` — 解答画像227（show ipv6 interface）
- Chapter 11 Q25: `AB` → `E` — 解答画像228（show ipv6 route）
- Chapter 11 Q26: `AC` → `AD` — 解答画像228（主経路とAD 10のバックアップ）
- Chapter 12 Q3: `C` → `A` — 解答画像240（ip address dhcp）
- Chapter 12 Q4: `A` → `C` — 解答画像240（DHCPプール内 default-router）
- Chapter 12 Q8: `BC` → `B` — 解答画像246（RFC1918）
- Chapter 12 Q9: `B` → `D` — 解答画像246（内部グローバルアドレス）
- Chapter 12 Q31: `E` → `D` — 解答画像251（サイト間VPNのIPsec）
- Chapter 14 Q23: `B/A/F/G` → `B,C,D,L / A,E,I / F,H,J / G,K` — 解答画像284（ROM/RAM/NVRAM/FLASHの対応）
- Chapter 14 Q41: `B` → `C` — 解答画像291（ingress・egress・export version 5）

## 確認メモ

- Chapter 12 Q11〜Q16、Q18、Q36、Q38は指定されたキーと解答ページ243〜254が一致。
- Chapter 15は解答ページ299〜311を通して再確認し、JSONキーの変更なし。
- Chapter 8 Q24は解答ページの `B,C,F` と一致。Chapter 8のサンプルにも追加修正なし。
- 非ordered/mapping問題の `selectCount` は、すべて解答配列長と一致することを検証済み。
