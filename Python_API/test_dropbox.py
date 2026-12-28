import os
import dropbox
from dotenv import load_dotenv
from pathlib import Path

load_dotenv(Path(__file__).resolve().parent / ".env")

dbx = dropbox.Dropbox(os.getenv("DROPBOX_ACCESS_TOKEN"))

result = dbx.files_list_folder("/Incoming")

print("Files found in Incoming:")

if not result.entries:
    print("No files found.")

for entry in result.entries:
    print("-", entry.name)