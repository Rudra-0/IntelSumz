import pypdf
import os
from typing import Optional

class PDFProcessor:
    def __init__(self, pdf_path: str):
        self.pdf_path = pdf_path
        self.text = ""
        self.page_count = 0
        
    def extract_text(self, progress_callback=None) -> str:
        """Extract text from PDF file with progress updates"""
        try:            
            with open(self.pdf_path, 'rb') as file:
                pdf_reader = pypdf.PdfReader(file)
                self.page_count = len(pdf_reader.pages)
                
                extracted_text = []
                
                for i, page in enumerate(pdf_reader.pages):
                    text = page.extract_text()
                    if text:
                        extracted_text.append(text)
                    
                    if progress_callback:
                        progress = int((i + 1) / self.page_count * 100)
                        progress_callback(progress, f"Extracting page {i+1}/{self.page_count}")
                
                self.text = "\n\n".join(extracted_text)
                return self.text
                
        except Exception as e:
            raise Exception(f"Error extracting text from PDF: {str(e)}")
    
    def get_text_stats(self) -> dict:
        """Get statistics about the extracted text"""
        words = self.text.split()
        return {
            'pages': self.page_count,
            'characters': len(self.text),
            'words': len(words),
            'estimated_reading_time_minutes': len(words) / 200
        }
