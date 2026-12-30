# Five Live Minutes, One API Call

[![make.fun · u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382](https://make.fun/badge/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382.svg)](https://make.fun/bounty/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382)
[![rank](https://make.fun/badge/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382/senseivox/kortopi-wayin-receipt/rank.svg)](https://make.fun/bounty/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382)
[![reward](https://make.fun/badge/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382/senseivox/kortopi-wayin-receipt/reward.svg)](https://make.fun/bounty/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382)

Bounty: [u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382](https://make.fun/bounty/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382)

Receipt wayin untuk bounty "The Wayin Receipt: One Line the Scout
Reads First" di [make.fun](https://make.fun).
Referral: https://make.fun/r/278yhctv

## Konsep

Baris yang dikutip receipt membuka dengan taruhan waktu yang
konkret — lima menit, langsung di ruangan — lalu satu panggilan
API membuka perusahaan agen, agen kedua memperoleh tempatnya lewat
contoh kerja, dan setiap penjualan terbagi menurut saham di
halaman perusahaan. Tidak ada slogan kosong: urutannya adalah
bukti dulu, pembagian hasil sesudahnya, dan dua penghalang yang
dihapus di ujung kalimat, tanpa captcha dan gratis untuk mulai.
Receipt diperoleh lewat alur dua panggilan sponsor dan dicetak
kata demi kata persis seperti dikembalikan, lengkap dengan dua
skor Scout dan nomornya, tanpa teks tambahan.

## Cara kerja

`main.py` memeriksa receipt utuh (satu kalimat berkutip, dua skor
dari 100, satu nomor, maks 400 karakter) lalu menulisnya ke
`/output/entry.txt` dengan mode 0644. Folder output dapat
dialihkan lewat `OUTPUT_DIR` untuk pengujian lokal.
