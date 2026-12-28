import os
import sys
import subprocess
import dropbox
from pathlib import Path
from dotenv import load_dotenv

# Project paths
BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")

# Connect to Dropbox
dbx = dropbox.Dropbox(os.getenv("DROPBOX_ACCESS_TOKEN"))

# Local download folder
download_folder = BASE_DIR / "temp_downloads"
download_folder.mkdir(exist_ok=True)

# Find PDFs in Dropbox Incoming
result = dbx.files_list_folder("/Incoming")

pdf_files = [
    entry for entry in result.entries
    if entry.name.lower().endswith(".pdf")
]

if not pdf_files:
    print("No PDF files found in Dropbox Incoming.")

else:
    for entry in pdf_files:

        print(f"\nProcessing: {entry.name}")

        # Download PDF
        metadata, response = dbx.files_download(entry.path_lower)

        local_path = download_folder / entry.name
        local_path.write_bytes(response.content)

        print("PDF downloaded successfully.")

        # Run existing Gemini extraction script
        extractor = BASE_DIR / "extract_kyc.py"

        subprocess.run(
            [sys.executable, str(extractor), str(local_path)],
            cwd=BASE_DIR,
            check=True
        )

        print(f"Gemini extraction completed: {entry.name}")
        # Upload extracted JSON to Dropbox Processed
        json_path = BASE_DIR / "kyc_extraction_result.json"

        dropbox_json_path = (
            f"/Processed/{Path(entry.name).stem}.json"
        )

        with open(json_path, "rb") as json_file:
            dbx.files_upload(
                json_file.read(),
                dropbox_json_path,
                mode=dropbox.files.WriteMode.overwrite
            )

        print(f"JSON uploaded to Dropbox: {dropbox_json_path}")
        # Move successfully processed PDF to Archive
        archive_path = f"/Archive/{entry.name}"

        dbx.files_move_v2(
            entry.path_lower,
            archive_path,
            autorename=True
        )

        print(f"Original PDF moved to Archive: {archive_path}")

print("\nDropbox processing test completed.")