import time
import os
import pyautogui

lyrics = {
    "I text a postcard sent to you ~" : [4, 0],
    "Did it go throooouuuugh? ~" : [3, 1.5],
    "Sendin all my love to youuu ~" : [3.5, 3.7],
    "You are the moonlight of my life ~" : [4, 0.5],
    "Every niiiiight ~" : [3, 1],
    "Givin all my love to youuuu ~" : [4, 5],

}

def print_per_character(line, duration) :
    num_char = len(line)
    delay = duration / num_char
    for char in line:
        print(char, end='', flush=True)
        time.sleep(delay)
    print()


def print_lyrics(lyrics) :
    for line, duration in lyrics.items():
        print_per_character(line, duration[0])
        time.sleep(duration[1])


def switch_tab():
    # Tahan tombol Alt
    pyautogui.keyDown('alt')

    # Tekan Tab untuk berpindah aplikasi
    pyautogui.press('tab')

    # Lepas tombol Alt
    pyautogui.keyUp('alt')

    # Putar musik
    time.sleep(1)
    pyautogui.press('space')
    time.sleep(1)

    # Tahan tombol Alt
    pyautogui.keyDown('alt')

    # Tekan Tab untuk berpindah aplikasi
    pyautogui.press('tab')

    # Lepas tombol Alt
    pyautogui.keyUp('alt')

    time.sleep(15)


def main() :
    os.system('cls')
    print("-----------------------------------")
    print("  Last Night on Earth - Green Day  ")
    print("-----------------------------------\n")
    switch_tab()
    print_lyrics(lyrics)

main()