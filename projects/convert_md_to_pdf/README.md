# Markdown to PDF Converter

This script takes in a `.md` file and outputs a `.pdf` file.

### Requirements

- Python >= 3.8
- markdown-pdf
- markdown-it-py
- PyMuPDF

### Steps

In this program, you provide the path for the markdown file you want to convert into PDF.  
You may also provide the path where you want your output PDF file to be stored.  
By default, the output PDF will be saved in the `temp` folder in the same directory.

### Features

- Convert UTF-8 text in any language
- Embed images in markdown
- Generate clickable hyperlinks
- Create tables from markdown
- Table of Contents (TOC) from headings

### Example Usage

1. Open terminal or command prompt.
2. Activate your virtual environment (if using one).
3. Run the script:

```bash
python converter.py
```

4. When prompted:
   Enter the path of your markdown (.md) file: README.md
   Enter the output path of your PDF file:

5. The PDF will be generated in the temp folder (or the path you specify).
