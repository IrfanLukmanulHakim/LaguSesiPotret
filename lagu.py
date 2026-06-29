import time
import sys
from rich.console import Console
from rich.text import Text

console = Console()

def mainkan_lirik():
    
    daftar_lirik = [
        ("Sesi potret yang selalu kubenci", "bold white", 2.5),
        ("Aneh rasanya kau tak di sini", "bold white", 3.2),
        ("Susunan barisannya tak sama lagi", "bold white", 2.5),
        ("Oh-oh-oh, satu, dua, tiga", "bold white", 3.0),
        ("Ini nyata, kau telah pergi\n", "bold white", 6.0),  
        ("Ku bertamu ke rumah barumu", "bold white", 3.2),
        ("Tak ada kamu", "bold white", 1.5),
        ("Hanya papan dan namamu", "bold white", 2.1),
        ("Mana ocehan, wewangian khasmu?\n", "bold white", 2.4),
        ("Jarak ini terlalu jauh", "bold white", 1.2),
        ("Kalau rindu, aku tak mampu", "bold white", 1.2),
        ("Sesal hatiku tak sempat temani kamu", "bold white", 1.9),
        ("Harusnya kubisikkan kata ajaib ke telingamu", "bold white", 2.8),
        ("Soal ikhlas, ternyata aku masih amatir", "bold white", 2.),
        ("Masih sangat amatir", "bold white", 1.0),
    ]

    console.print("[bold cyan]🎵 Sedang Memutar: Sesi Potret - Song By Ari Lesmana 🎵[/bold cyan]\n")

    for baris, warna, jeda in daftar_lirik:
        teks_berwarna = Text()
        
        # Efek mengetik karakter satu per satu
        for karakter in baris:
            teks_berwarna.append(karakter, style=warna)
            console.print(teks_berwarna, end="\r")
            sys.stdout.flush() # Memastikan output langsung keluar di terminal
            time.sleep(0.08) # Kecepatan mengetik per karakter
        
        print() # Pindah ke baris baru setelah satu baris lirik selesai
        time.sleep(jeda)

    console.print("\n[italic grey50]✨ Terimakasih sudah mendengarkan... ✨[/italic grey50]")

if __name__ == "__main__":
    try:
        mainkan_lirik()
    except KeyboardInterrupt:
        console.print("\n[bold red]\nMusik dimatikan paksa.[/bold red]")