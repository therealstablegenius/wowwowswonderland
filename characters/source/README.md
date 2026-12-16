# Original cast guides

For everyday reading, open [Meet the Alphabet Characters](../meet-the-alphabet-characters.pdf) or the [earlier cast guide](../archive/characters.pdf). Both copies preserve the original text, page layout and illustration dimensions. They use JPEG compression for the illustrations.

This folder stores the original PDFs in numbered parts to fit the upload size limit. Download the repository ZIP and extract it, or clone the repository. Run the following command from the repository root with Python 3.

```sh
python3 characters/source/restore.py
```

On Windows, use `py -3 characters/source/restore.py`. The script uses the Python standard library, verifies each file against its original SHA-256 checksum and writes the PDFs to `characters/source/restored/`. It leaves existing files untouched.

| Original | Parts | Bytes |
| --- | ---: | ---: |
| Meet the Alphabet Characters.pdf | 5 | 61,899,772 |
| Characters.pdf | 4 | 38,557,201 |
