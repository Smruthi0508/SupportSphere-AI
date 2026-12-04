
from pathlib import Path
from pypdf import PdfReader
import re


def load_pdf_documents(folder_path="documents"):
    documents = []
    folder = Path(folder_path)

    if not folder.exists():
        print(f"Folder not found: {folder}")
        return documents

    for pdf_file in folder.glob("*.pdf"):
        reader = PdfReader(str(pdf_file))

        for page_number, page in enumerate(reader.pages, start=1):
            text = page.extract_text() or ""

            if not text.strip():
                continue

            current_section = None
            section_lines = []

            for line in text.splitlines():
                line = line.strip()

                if not line:
                    continue

                # Match actual Markdown section headings,
                # such as: ## 1. Standard Refund Policy
                match = re.match(
                    r"^#{1,6}\s+(\d+)\.\s+(.+)$",
                    line
                )

                if match:
                    # Save the previous section.
                    if current_section is not None and section_lines:
                        documents.append({
                            "text": "\n".join(section_lines),
                            "source": pdf_file.name,
                            "page": page_number,
                            "section": current_section
                        })

                    current_section = (
                        f"Section {match.group(1)}: {match.group(2)}"
                    )

                    section_lines = [line]

                elif current_section is not None:
                    section_lines.append(line)

            # Save the final section.
            if current_section is not None and section_lines:
                documents.append({
                    "text": "\n".join(section_lines),
                    "source": pdf_file.name,
                    "page": page_number,
                    "section": current_section
                })

    return documents
