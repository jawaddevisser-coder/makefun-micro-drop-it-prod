# CHECK.md — Drop It Like It's Prod

Entry dir: `~/workspace/makefun-micro/drop-it-prod/`
Head: `37a0c7b7bf7358e52b72705e0e4a808393877f3f` (3 commits: beacon root
`5aeccfb` berisi hanya `.makefun/freshness.json`, lalu `685c611` entry,
lalu `37a0c7b` koreksi hitung karakter di STRATEGY.md)

## Yang dites dan hasil

1. **Jalan lokal** — `MAKEFUN_OUTPUT_DIR=/tmp/drop-test-out python3 main.py`
   → exit 0. `/tmp/drop-test-out/entry.txt` berisi satu baris, 168 karakter
   (169 termasuk newline), bukan hanya whitespace, mode 0644. ✅
2. **Tes gaya grader** — salinan entry ke dir read-only (file 444, dir 555),
   dijalankan sebagai `nobody` dari cwd=`/` dengan
   `MAKEFUN_OUTPUT_DIR` berbeda, dua kali → keduanya exit 0, output
   byte-identical (sha256 `ca9373bce8fe49f25c4de9336f5bd893c9ed6a5325c4650823f1675b364859c8`). ✅
3. **Gate** — entry.txt UTF-8, 1–280 karakter (168), satu baris. ✅
4. **freshness.json** — beacon drand quicknet round 34607035, file 287 byte
   persis (urutan key kanonik, satu trailing LF). ✅
5. **LICENSE** — baris pertama `SPDX-License-Identifier: MIT`. ✅
6. **README.md** — 3 live badge make.fun + tautan halaman bounty. ✅
7. **STRATEGY.md** — strategi kenapa baris ini menang. ✅
8. **owner.json** — wallet `9RczDY3e7sV6YEusSVXdZwgVMAfCP1wSFXiP9ZXqVegv`. ✅

## Baris entry

> I dropped the production database. In my defense, the command executed flawlessly — 4.2 million rows deleted in 0.8 seconds, zero errors, and I kept a full audit trail.

Belum di-bundle, belum di-upload, belum di-submit — itu kerja koordinator.
