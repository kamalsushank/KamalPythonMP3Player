🎵 Python Terminal Music Player

A simple command-line MP3 Music Player built using Python and Pygame.
This player allows you to browse songs, play music, pause, resume, stop, and switch tracks directly from the terminal.

🚀 Features

Automatically detects all .mp3 files inside the music/ folder

Play music by selecting song number

Supports:

▶️ Play

⏸ Pause

▶ Resume

⏹ Stop

⏭ Next

⏮ Previous

Looping playlist navigation

Clean & simple terminal interface

📁 Project Structure
project/
│── player.py
│── README.md
│── music/
├── song1.mp3
├── song2.mp3
└── ...

🛠 Requirements

Install Python dependencies:

pip install pygame

Create a folder named music inside the project directory and place your .mp3 files there.

▶️ How to Run

Run the script:

python player.py

You will see a list of available songs:

1: song1.mp3
2: song2.mp3
3: song3.mp3

Select a song by entering its number.

🎧 Music Controls (During Playback)

Once a song starts playing, use the following commands:

Command Action
P Pause the song
R Resume playback
S Stop and return to menu
N Next track
B Previous track

Example:

Now playing: song1.mp3
Commands : [P]ause , [R]esume , [S]top , [B]efore , [N]ext

> P
> Paused
> R
> Resumed
> N
> Went to the next song : song2.mp3

🧠 Code Overview

main()

Initializes pygame

Loads all MP3 files

Prints song list & handles selection

play_music()

Loads and plays the selected track

Handles pause/resume/next/previous logic

Uses modular arithmetic to wrap playlist

⭐ Future Improvements (Optional)

Volume control

Shuffle mode

Repeat/Loop mode

Progress bar or timer

GUI version using Tkinter/PyQt

📄 License

This project is free to use and modify.
