import os
import csv
from pypdf import PdfReader
from docx import Document
from pptx import Presentation
from openpyxl import load_workbook
from striprtf.striprtf import rtf_to_text


def extract_text_from_file(file_path):
    extension = os.path.splitext(file_path)[1].lower()

    # PDF
    if extension == ".pdf":
        reader = PdfReader(file_path)
        text = ""

        for page in reader.pages:
            page_text = page.extract_text()

            if page_text:
                text += page_text + "\n"

        return text

    # DOCX
    elif extension == ".docx":
        document = Document(file_path)

        return "\n".join(
            paragraph.text
            for paragraph in document.paragraphs
        )

    # TXT / MD
    elif extension in [".txt", ".md"]:
        with open(file_path, "r", encoding="utf-8") as file:
            return file.read()

    # RTF
    elif extension == ".rtf":
        with open(file_path, "r", encoding="utf-8") as file:
            rtf_content = file.read()

        return rtf_to_text(rtf_content)

    # PPTX
    elif extension == ".pptx":
        presentation = Presentation(file_path)
        text = ""

        for slide in presentation.slides:
            for shape in slide.shapes:
                if hasattr(shape, "text"):
                    text += shape.text + "\n"

        return text

    # XLSX
    elif extension == ".xlsx":
        workbook = load_workbook(
            file_path,
            data_only=True
        )

        text = ""

        for sheet in workbook.worksheets:
            for row in sheet.iter_rows(values_only=True):
                text += " ".join(
                    str(cell)
                    for cell in row
                    if cell is not None
                ) + "\n"

        return text

    # XLS
    elif extension == ".xls":
        import xlrd

        workbook = xlrd.open_workbook(file_path)

        text = ""

        for sheet in workbook.sheets():
            for row in sheet.get_rows():
                text += " ".join(
                    str(cell.value)
                    for cell in row
                    if cell.value != ""
                ) + "\n"

        return text

    # CSV
    elif extension == ".csv":
        text = ""

        with open(
            file_path,
            "r",
            encoding="utf-8",
            errors="ignore"
        ) as file:

            reader = csv.reader(file)

            for row in reader:
                text += " ".join(row) + "\n"

        return text

    # DOC - Microsoft Word
    elif extension == ".doc":
        try:
            import win32com.client

            word = win32com.client.Dispatch("Word.Application")
            word.Visible = False

            document = word.Documents.Open(
                os.path.abspath(file_path)
            )

            text = document.Content.Text

            document.Close(False)
            word.Quit()

            return text

        except Exception as e:
            return f"Could not read DOC file: {e}"

    # PPT - Microsoft PowerPoint
    elif extension == ".ppt":
        try:
            import win32com.client

            powerpoint = win32com.client.Dispatch(
                "PowerPoint.Application"
            )

            presentation = powerpoint.Presentations.Open(
                os.path.abspath(file_path),
                WithWindow=False
            )

            text = ""

            for slide in presentation.Slides:
                for shape in slide.Shapes:
                    if hasattr(shape, "TextFrame"):
                        if shape.HasTextFrame:
                            text += shape.TextFrame.TextRange.Text
                            text += "\n"

            presentation.Close()
            powerpoint.Quit()

            return text

        except Exception as e:
            return f"Could not read PPT file: {e}"

    else:
        return "Unsupported file format."