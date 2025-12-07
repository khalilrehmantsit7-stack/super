import os

class PDFService:
    def generate_fir_pdf(self, fir_data: dict) -> str:
        """
        Generate a PDF for the FIR and return the file path.
        """
        # Mock PDF generation
        # In production, use reportlab or pdfkit
        
        pdf_dir = "/app/pdfs"
        if not os.path.exists(pdf_dir):
            os.makedirs(pdf_dir, exist_ok=True)
            
        filename = f"fir_{fir_data['id']}.pdf"
        filepath = os.path.join(pdf_dir, filename)
        
        with open(filepath, "w") as f:
            f.write(f"FIR REPORT #{fir_data['id']}\n")
            f.write(f"Status: {fir_data['status']}\n")
            f.write(f"Content: {fir_data['content_text']}\n")
            f.write(f"Language: {fir_data['language']}\n")
            
        return filepath
