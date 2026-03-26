import sys
import os


def get_file_extension(filename):
    name, extension = os.path.splitext(filename)

    if extension == "":
        print("No extension found for the file")

    return extension[1:]  

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("give the filename and access file")
        sys.exit(1)
    filename = sys.argv[1]
    try:
        ext = get_file_extension(filename)
        print(ext)
    except Exception as e:
        print("Error:", e)