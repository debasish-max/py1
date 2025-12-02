import time
import os

import pygame
from colorama import init, Fore, Style

init(autoreset=True)


def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")
                                          
def play_song_with_karaoke(audio_file, lyrics_with_timestamps, song_title="Sochegi Kya Tu"):
    # Initialize mixer
    pygame.mixer.init()

    try:
        pygame.mixer.music.load(audio_file)
    except pygame.error as e:
        print(f"Error loading audio file: {e}")
        return

    pygame.mixer.music.play()

    start_time = time.time()

    clear_screen()
    print(f"\n{Fore.CYAN + Style.BRIGHT}🎵 Playing: {song_title} 🎵{Style.RESET_ALL}\n")
    time.sleep(1)

    for i, (timestamp, line) in enumerate(lyrics_with_timestamps):
        while time.time() - start_time < timestamp:
            time.sleep(0.01)

        clear_screen()
        print(f"{Fore.CYAN + Style.BRIGHT}🎵 {song_title} 🎵\n")

        if i > 0:
            prev_line = lyrics_with_timestamps[i - 1][1]
            print(Style.DIM + prev_line + Style.RESET_ALL + "\n")

        print(Fore.YELLOW + Style.BRIGHT + ">> " + line + " <<" + Style.RESET_ALL + "\n")

        if i + 1 < len(lyrics_with_timestamps):
            next_line = lyrics_with_timestamps[i + 1][1]
            print(Style.DIM + f"(Next: {next_line})" + Style.RESET_ALL)

    time.sleep(2)
    clear_screen()
    print(f"{Fore.GREEN + Style.BRIGHT}\n🎵 Song Finished 🎵{Style.RESET_ALL}\n")

lyrics = [
    (0.5, "Ohh… Sochu Ke Milni Te Bolanga Ki"),
    (4.5, "Teri Ta Gallan Ch Shayari"),
    (8.1, "Vekhegi Mainu Te Sochegi Kya Tu?"),
    (12.4, "Mitti Da Banda Main Tu Ta Pari"),
    (16.5, "Ishq De Galiyaan Ch Khoya Ae Dil Ve"),
    (20.0, "Aas Lagaye Ki Aave Tu Mil Ve"),
    (23.8, "Kol Tere Mainu Aan De Soniyo"),
    (27.0, "Karaan Main Kitne Jatan Oh Soniyo"),
]

audio_path = "sochegi_kya_tu.mp3"

if __name__ == "__main__":
    play_song_with_karaoke(audio_path, lyrics, song_title="Sochegi Kya Tu")