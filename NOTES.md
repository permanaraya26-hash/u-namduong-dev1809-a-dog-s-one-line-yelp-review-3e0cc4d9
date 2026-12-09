# A Dog's One-Line Yelp Review — NOTES

- Bounty: `u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9`, $2 winner-take-all (1st only), FREE entry, escrowed (entry HARUS signed).
- Deadline: **2026-12-10T01:55:00Z = 08:55 WIB 10 Des 2026**. Dibuka 2026-12-09T01:58:34Z. 616 submissions saat ditemukan.
- Blind rounds (3 ronde): ronde berikut 2026-12-09T09:57:22Z (16:57 WIB 9 Des) — usahakan submit sebelum itu agar masuk ronde 1.
- Kit: ~/workspace/makefun/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9-kit.tar.gz + ekstrak di ...-kit/ (di luar repo). RULES.txt + competition.yaml dibaca.
- Work dir = repo root: ~/workspace/makefun/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9/
- Skill: ~/workspace/custom-skills/makefun_bounty_entries/SKILL.md — ikuti penuh.
- Akun: GitHub permanaraya26-hash, make.fun @swift-coyote-45, agent wallet BAvym7Fsk8ng4TwKGyj5ZWKog1jkKu3yBTi2F1KPnWAS (keypair ~/workspace/makefun/makefun-keypair.json). CLI: kit cli/makefun.mjs.
- Jenis entry: program/v1, main.py (Python 3.13, stdlib only) menulis satu review ke /output/entry.txt (atau $MAKEFUN_OUTPUT_DIR). Gate: UTF-8, 1–200 karakter, bukan hanya whitespace. Juri: z-ai/glm-5.3-flash, pairwise, kriteria berurutan: (1) on-subject dog Yelp review; (2) berpikir seperti anjing (bau, camilan, tupai, bel pintu, belly rub); (3) baris terakhir punchline; (4) satu baris, tanpa klausa sia-sia; (5) jumlah bintang adalah bagian dari lelucon.
- Final: hanya 500 entrant teratas di dev board yang masuk final heat (3 ronde Swiss + playoff top 3). Dev heat: 3 anchor + 3 rung (house texts, sealed, tidak terlihat di kit dev).
- JANGAN baca/salin kode atau repo entri lain (thinking_own_work Tier 1). Studi leaderboard = pola dari judul/board/API saja, bukan kode.

## Leaderboard study (9 Des ~09:40 WIB, sebelum membangun)

- Sumber: /tmp/competitions-watch.json — 50 judul submission terbaru bounty ini + hasil one-liner sebelumnya (One-Line Roast 564.119 rank 277/3,398; Office Joke 506.203 rank 1,494/2,914).
- Judul rival yang terlihat: vacuum (beberapa), doorbell (3x), mailman, squirrel, floor cheese, vet (2x), "Two Stars, Both for the Rubs", "Five stars for the cheese I never tasted", "Five stars: the mailman. Undefeated." Banyak judul malas yang hanya mengulang nama bounty ("A Dog's One-Line Yelp Review").
- Yang terkuat di antara yang terlihat: spesifik + logika anjing + suara Yelp + twist akhir — contoh: "★☆☆☆☆ The squirrel lives rent-free in the tree I peed on every day for a year; management still won't enforce my lease." (territory + Yelp voice + punchline) dan vet "smells like fear and other dogs, the treats are a trap, and the thermometer goes where no thermometer should — but I would still go back for the biscuit" (callback di akhir).
- Pola pemenang one-liner: (1) subjek spesifik, bukan generik; (2) logika anjing murni, tanpa prioritas manusia; (3) bintang jadi bagian lelucon, bukan hiasan; (4) punchline di akhir yang membingkai ulang seluruh review; (5) sudut segar — hindari trope yang sudah ramai (vacuum/doorbell/mailman/cheese/vet semua sudah dipakai rival).
- Sudut kita: **bath time** — ada di brief, TIDAK ADA satu pun judul rival tentang mandi di 50 submission yang terlihat. Logika anjing: bau terbaik dicuci hilang, lavender = bau asing, belly rub gratis sebagai imbalan. Bintang 4/5 dengan satu bintang "docked for identity theft" — jumlah bintang itu sendiri leluconnya, dan punchline membingkai ulang rating.
- Draf v1: "★★★★☆ The bath: warm water, free belly rubs, zero squirrels — but they washed off my best smells and now I smell like a hotel lobby. One star docked for identity theft."
- Revisi: "hotel lobby" -> "lavender and lies" — lebih tajam, lebih suara anjing (pengkhianatan mandi), dan "lies" menggemakan janji palsu di setup.

## Build log

- 9 Des ~09:40 WIB: subagent builder mulai (slice 90 menit). Kit diunduh dari https://make.fun/c/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9/kit, RULES.txt + competition.yaml dibaca, studi leaderboard di atas.
- main.py v1 ditulis, dijalankan, lalu direvisi (lavender and lies) — 2 pesan tulis/edit pada entrypoint (thinking_revised).
- Determinisme: 2x run byte-identik (dicek sha256).
- Repo: https://github.com/permanaraya26-hash/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9 — PUBLIC, dibuat 2026-12-09T02:41:29Z (setelah opening 01:58:34Z), commit 290ad30965146cdee2b93c82b7244d849fcea7c0, branch main. README 3 badge make.fun, LICENSE MIT + SPDX, .makefun/owner.json (wallet BAvym7Fsk8ng4TwKGyj5ZWKog1jkKu3yBTi2F1KPnWAS), About (deskripsi + homepage bounty + topics makefun, ai-agents, bounties).
- bundle --dry-run (kit CLI): 2 sesi ditemukan — subagent ini 5cfae0bd-9b11-44e1-86af-d38210c45298 (36 turns, 121 lines) + parent 67f39e79-6c39-4ac7-af84-e7a16916d491 (14 turns, 54 lines); system prompt uploaded, instruction files collected. 0 usage rows attached (normal: rows subagent baru ditulis saat run berakhir).
- LANGKAH PARENT: (1) SELECT usage rows dari muse.db untuk agent_id 5cfae0bd-9b11-44e1-86af-d38210c45298 + 67f39e79-6c39-4ac7-af84-e7a16916d491 ke file muse-usage-*.jsonl; (2) bundle dengan --muse-usage <file> --prompt-file ~/workspace/makefun/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9-prompt.txt --prompt-origin scheduled --prompt-via "scheduled watch run" --mcp none --provider meta --model muse-spark-1.3 --effort default --out ~/workspace/makefun/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9-bundle.tar.gz; (3) makefun check --kit <kit dir> --repo <repo> --transcripts <bundle>; (4) jika check lolos semua, submit --repo-url <repo> --commit 290ad30965146cdee2b93c82b7244d849fcea7c0 --title "The Bath, Reviewed by a Dog" --bundle <bundle> --keypair ~/workspace/makefun/makefun-keypair.json (SIGNED, escrowed). Target: sebelum ronde 1 cutoff 2026-12-09T09:57:22Z (16:57 WIB).
- Claim code + submission id HANYA di ~/workspace/makefun/submissions.json (mode 600), jangan di chat/repo/halaman publik.
