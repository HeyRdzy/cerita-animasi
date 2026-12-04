#!/usr/bin/env python3
"""Cerita Pendek Terbaik untuk Animasi AI - make.fun entry.

Writes one short story (Bahasa Indonesia) to /output/entry.txt.
"""
import os

STORY = """Setiap pagi, Nara menggambar di trotoar depan warung ibunya: kucing oranye, bangau berkaki satu, dan seekor paus yang ekornya tidak muat di trotoar.

Setiap malam, Pak Darman menyapu semuanya. Suatu malam, sapunya ragu di ekor paus. Sapunya meninggalkan bekas abu-abu, embernya berdenting, dan Nara mengintip dari balik pintu warung sambil menggenggam kapur sampai jarinya putih.

Suatu pagi Nara menggambar ayahnya, dari foto kusut di dompet ibu: topi lusuh, senyum miring, perahu kecil di belakang bahunya.

Malam itu hujan turun deras. Nara menutup pintu warung rapat-rapat.

Pagi harinya, Pak Darman tertidur di trotoar, payung terbuka di atas gambar ayah Nara, bajunya basah kuyup, kapurnya kering. Ia mengenal topi itu: dulu ia melaut bersama ayah Nara, sebelum laut mengambilnya.

Nara mengambil kapur putih, menggambar payung kecil di atas kepala Pak Darman, lalu duduk di sampingnya sampai ia bangun. Sejak hari itu, sapu Pak Darman selalu berhenti di ekor paus."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(STORY)

if __name__ == "__main__":
    main()
