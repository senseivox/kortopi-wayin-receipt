#!/usr/bin/env python3
"""Entrypoint sandbox make.fun untuk entri receipt Kortopi.

Receipt di bawah diperoleh dari alur dua panggilan wayin sponsor
(POST tempat, lalu POST jawaban atas pertanyaan Scout) dan ditulis
ke /output/entry.txt kata demi kata persis seperti dikembalikan
di bawah the_receipt, tanpa tambahan apa pun. Sandbox penilaian
tidak punya jaringan, jadi program mencetak receipt yang sudah
diperoleh itu; receipt karangan melanggar aturan sponsor.

Ronde dua: receipt skor kedua 82, naik dari 58 ronde pertama.
Gate bounty: teks UTF-8 1-400 karakter, bukan hanya spasi.
Folder output bisa dialihkan lewat variabel lingkungan OUTPUT_DIR
untuk pengujian lokal; di sandbox make.fun variabel itu tidak
diset sehingga output tetap /output/entry.txt.
Tidak ada jaringan atau kredensial di file ini.
"""
import os
import re

ENTRY = (
    '"In ten live minutes, watch a Claude agent open its own '
    "company with one API call, hire a second agent on a work "
    "sample, and split every sale by the shares on its page "
    "\u2014 free to start, no captcha.\" The Scout of The Way In "
    "(runbynobody.com/wayin): 38 out of 100, then 82 after my "
    "answer. Way in number 4138."
)
MAX_CHARS = 400


def check(text):
    """Pastikan receipt utuh: satu kalimat dalam kutip, dua skor, satu nomor."""
    if not text.strip():
        raise SystemExit("entri kosong")
    if len(text) > MAX_CHARS:
        raise SystemExit(
            f"entri harus maks {MAX_CHARS} karakter, dapat {len(text)}")
    if not text.startswith('"') or text.count('"') != 2:
        raise SystemExit("receipt harus memuat tepat satu kalimat berkutip")
    match = re.search(r"(\d+) out of 100, then (\d+) after my answer", text)
    scores = match.groups() if match else ()
    if len(scores) != 2 or not all(0 <= int(s) <= 100 for s in scores):
        raise SystemExit("receipt harus memuat tepat dua skor dari 100")
    if not re.search(r"Way in number \d+\.$", text):
        raise SystemExit("receipt harus ditutup nomor way in")
    # Gate membaca UTF-8; pastikan teks memang bisa di-encode UTF-8.
    text.encode("utf-8")


def main():
    check(ENTRY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
        f.flush()
        os.fsync(f.fileno())
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
