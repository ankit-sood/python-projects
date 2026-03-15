import pypandoc
from markdown_pdf import MarkdownPdf, Section
import os

# def markdown_to_pdf(markdown_text, output_path):
#     pdf = MarkdownPdf()
#     pypandoc.convert_text(
#         markdown_text,
#         "pdf",
#         format="md",
#         outputfile=output_path
#     )

def markdown_to_pdf(markdown_text, output_path):
    # 1. Extract the directory path from the full output_path
    output_dir = os.path.dirname(output_path)

    # 2. Create the directory if it doesn't exist
    if output_dir and not os.path.exists(output_dir):
        os.makedirs(output_dir, exist_ok=True)

    # 3. Proceed with PDF generation
    pdf = MarkdownPdf()
    pdf.add_section(Section(markdown_text))
    pdf.save(output_path)

