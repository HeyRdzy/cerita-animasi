#!/usr/bin/env python3
"""Cerita Pendek Terbaik untuk Animasi AI - make.fun entry.

Writes one short story (Bahasa Indonesia) to /output/entry.txt.
"""
import os

STORY = """Setiap pagi, Nara menggambar di trotoar depan warung ibu: kucing oranye, bangau berkaki satu, dan seekor paus yang ekornya tidak muat di trotoar.

Setiap malam, Pak Darman menyapu semuanya. Suatu malam, sapunya ragu di ekor paus. Sapunya meninggalkan bekas abu-abu, embernya berdenting, dan Nara mengintip dari balik pintu sambil menggenggam kapur sampai jarinya putih.

Suatu pagi Nara menggambar ayahnya, dari foto kusut di dompet ibu: topi lusuh, senyum miring, perahu kecil di belakang bahunya.

Malam itu hujan deras. Nara menutup pintu rapat-rapat.

Paginya, Pak Darman tertidur di trotoar, payung terbuka di atas gambar ayah Nara, bajunya basah kuyup, kapurnya kering. Jarinya menyentuh perahu kecil itu, lalu ia melepas topi lusuhnya dan meletakkannya di samping gambar itu.

Nara mengambil kapur, menggambar payung kecil di atas kepala Pak Darman, lalu duduk di sampingnya. Sejak hari itu, sapu Pak Darman selalu berhenti di ekor paus, dan pausnya tumbuh sedikit setiap pagi."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(STORY)

if __name__ == "__main__":
    main()
