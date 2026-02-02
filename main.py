import os
import re
import PyPDF2
from pdfminer.high_level import extract_text
from tts import TTS

def split_pdf(input_pdf, dest, output_prefix, page_count):
    pdf_paths=[]
    with open(input_pdf, "rb") as file:
        reader = PyPDF2.PdfReader(file)
        total_pages = len(reader.pages)

        for i in range(0, total_pages, page_count):
            writer = PyPDF2.PdfWriter()
            for j in range(i, min(i + page_count, total_pages)):
                writer.add_page(reader.pages[j])

            output_filename = f"{output_prefix}_{(i//page_count)+1}.pdf"
            path=os.path.join(dest,output_filename)
            pdf_paths.append(path)
            with open(path, "wb") as output_file:
                writer.write(output_file)
    return pdf_paths
                
dest_path=r"C:\Users\HUSEYINKEREM\Desktop\IsGuc\Babam\audios"
voice_name_male="tr-TR-Standard-E"
voice_name_female="tr-TR-Standard-D"
ses=TTS(dest_path=dest_path,voice_name=voice_name_male)                

path=r"C:\Users\HUSEYINKEREM\Desktop\IsGuc\Babam\kitap.pdf"
dest=r"C:\Users\HUSEYINKEREM\Desktop\IsGuc\Babam\splitted_pdfs"
pdf_name="deneme"

file_paths=split_pdf(path,dest,pdf_name,5)

for i,file in enumerate(file_paths):
    text=""
    text+=f"Sayfa Sayısı {(i*5)+1}\n"
    text+=extract_text(file)
    
    text = re.sub(r"\.{5,}", "....", text)
    
    name=f"{pdf_name}{str(i*5+1)}-{str((i+1)*5)}"
    
    audio_name=ses.create_file_name(name)
    audio_array=ses.create_audio(audio_name,text)
    ses.save_audio(audio_array[0],audio_array[1])
    
print("basarili")
    