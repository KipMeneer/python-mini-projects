# -*- coding: utf-8 -*-

import os
from markdown_pdf import MarkdownPdf, Section

if not os.path.isdir("temp"):
    os.mkdir("temp")

mdpath = ""
pdfpath = ""

mdpath = input("Enter the path of your markdown (.md) file: ")
pdfpath = input("Enter the output path of your PDF file: ")

BASEDIR = os.path.realpath("temp")
print("Default output directory:", BASEDIR)

if len(pdfpath) == 0:
    pdfpath = os.path.join(
        BASEDIR,
        os.path.basename(os.path.normpath(mdpath)).replace(".md", "") + ".pdf"
    )

with open(mdpath, "r", encoding="utf-8") as f:
    markdown_text = f.read()

pdf = MarkdownPdf(toc_level=2, optimize=True)
pdf.add_section(Section(markdown_text))
pdf.meta["title"] = os.path.basename(mdpath)
pdf.meta["author"] = "Generated with markdown-pdf"

pdf.save(pdfpath)

print("PDF created at:", pdfpath)
