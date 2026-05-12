import colorama

import colorama as clm
from colorama import Fore, Style, init
import os
init()  
# initialize colorama

signatures = {
    # --- Images ---
    "89 50 4e 47": "PNG Image",
    "ff d8 ff e0": "JPEG Image",
    "ff d8 ff e1": "JPEG Image (EXIF)",
    "47 49 46 38": "GIF Image",
    "42 4d": "BMP Windows Bitmap",

    # --- Documents ---
    "25 50 44 46": "PDF Document",
    "50 4b 03 04": "ZIP / Office Open XML (DOCX/PPTX/XLSX)",
    "d0 cf 11 e0": "Legacy MS Office (DOC/PPT/XLS)",

    # --- Executables & Scripts (High Security Interest) ---
    "4d 5a": "Windows Executable (EXE/DLL)",
    "7f 45 4c 46": "Linux Executable (ELF)",
    "23 21": "Script File (Starts with #!)",
    "ca fe ba be": "Java Class File",

    # --- Compressed / Archives ---
    "37 7a bc af": "7-Zip Archive",
    "1f 8b": "Gzip Compressed File",
    "52 61 72 21": "RAR Archive",

    # --- Multimedia ---
    "66 74 79 70": "MP4 Video",
    "49 44 33": "MP3 Audio (with ID3 tag)",
}

def identify_file_type(file_path):
    with open(file_path.strip(), "rb") as f:
        header = f.read(8)
    hex_header = " ".join(f"{b:02x}" for b in header)
    print("Raw hex:", hex_header)
    


def main():
    # menu
    os.system("cls")
    print(f"{Fore.YELLOW}===File Extention Indentifier==={Style.RESET_ALL}\n")
    # ask for file path
    file_path = input("Enter File Path, To Analyze: ")
    # logic
    print("Magic Number Analysis:")
    load_ift = identify_file_type(file_path)
    load_ift

if __name__ == "__main__":
    main()
    
    
    