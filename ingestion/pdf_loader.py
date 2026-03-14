import fitz
import os

def load_pdfs(folder):
    documents = []
    
    for file in os.listdir(folder):
        if file.endswith('.pdf'):
            file_path = os.path.join(folder, file)
            doc = fitz.open(file_path)
            text = ""
            for page in doc:
                text += page.get_text()
            documents.append({"source": file, "text": text})
    return documents

if __name__ == "__main__":
    folder_path = "data/DocumentacionEmpresarial"
    pdf_texts = load_pdfs(folder_path)
    for idx, doc in enumerate(pdf_texts):
        print(f"Document {idx + 1} ({doc['source']}):\n{doc['text'][:500]}...\n")  # Print the first 500 characters of each document