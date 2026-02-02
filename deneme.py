from deep_translator import GoogleTranslator
from tts import TTS
import os
import PyPDF2
from pdfminer.high_level import extract_text
import stanza

text = extract_text(r"C:\Users\HUSEYINKEREM\Desktop\Babam\kitap-51.pdf")       

print(text) 
dest_path=r"C:\Users\HUSEYINKEREM\Desktop\Babam\audios"
voice_name_male="tr-TR-Standard-E"
voice_name_female="tr-TR-Standard-D"
ses=TTS(dest_path=dest_path,voice_name=voice_name_male)   
name="dene"
audio_name=ses.create_file_name(name)
audio_array=ses.create_audio(audio_name,text)
ses.save_audio(audio_array[0],audio_array[1])
