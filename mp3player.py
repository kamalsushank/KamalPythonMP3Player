import os
os.environ["PYGAME_HIDE_SUPPORT_PROMPT"] = "hide"
import pygame

def play_music(folder , song , mp3files , choice):
    file_path = os.path.join(folder , song)
    if not os.path.exists(file_path):
        print("File Not Found")
        return 
    pygame.mixer.music.load(file_path)
    pygame.mixer.music.play()
    print(f"Now playing {song}")
    print("Commands : [P]ause , [R]esume , [S]top , [B]efore , [N]ext" )
    while True:
        command = input("> ").upper()
        if command == "P":
            pygame.mixer.music.pause()
            print("Paused")
        elif command == "R":
            pygame.mixer.music.unpause()
            print("Resumed")
        elif command == "S":
            pygame.mixer.music.stop()
            print("Stopped")
            return
        elif command == "N":
            choice += 1
            choice = choice % len(mp3files)
            song = mp3files[choice]
            print(f"Went to the next song : {song}")
            file_path = os.path.join(folder , song)
            pygame.mixer.music.load(file_path)
            pygame.mixer.music.play()
        elif command == "B":
            if choice-1 >=0 :
                choice -= 1
            else:
                choice = len(mp3files)-1
            song = mp3files[choice]
            print(f"Went to the previous song : {song}")
            file_path = os.path.join(folder , song)
            pygame.mixer.music.load(file_path)
            pygame.mixer.music.play()
        else:
            print("invalid command")

def main():
    try: 
        pygame.mixer.init()
    except pygame.error as e:
        print(f"Error initializing the mixer: {e}")

    folder = "music"
    if not os.path.exists(folder):
        print(f"The folder '{folder}' does not exist.")
        return
    
    mp3files = [file for file in os.listdir(folder) if file.endswith(".mp3")]
    if not mp3files:
        print("No mp3 files found in the folder.")
        return
    
    while True:
        print(mp3files)

        for index , filename in enumerate(mp3files):
            print(f"{index + 1}: {filename}")

        choice_input = input("Select song name or number: ")
        if choice_input.lower() == "q":
            print("Exiting the player.")
            break
        if choice_input.isdigit() :
            choice = int(choice_input) - 1
            if choice < 0 or choice >= len(mp3files):
                print("Enter valid input ")
                continue
            selected_file = mp3files[choice]
            play_music(folder ,selected_file ,mp3files , choice)
        
if __name__ == "__main__":
    main()