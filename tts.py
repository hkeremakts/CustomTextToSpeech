import os
from google.cloud import texttospeech
import json
import spacy
import stanza

with open(r"C:\Users\HUSEYINKEREM\Desktop\SPAPI\env\Lib\site-packages\sp_packages\config.json", 'r') as config_file:
    config_data = json.load(config_file)
    
api_key=str(config_data["api_keys"]["google_cloud"])

class TTS:
    def __init__(self,dest_path,voice_name):
        self.dest_path=dest_path
        self.voice_name=voice_name
    

    def create_file_name(self,name):
        file_name=f"{name}.mp3"
        return file_name


    def create_audio(self,audio_name,text):
        os.environ["GOOGLE_APPLICATION_CREDENTIALS"]=api_key
      
        final_audio=b""
        audio_path=os.path.join(self.dest_path,audio_name)
        
        if len(text)>4000:
            chunks=self.parse_text_turkish(text)
            responses=[]
            for chunk in chunks:
                responses.append(self.vocalize_text(chunk))
                
            audio_list=list(map(lambda r:r.audio_content,responses))
                
            final_audio=b"".join(audio_list)
        else:
            response=self.vocalize_text(text)
            final_audio=response.audio_content       
            
        return (audio_path,final_audio)
    
    def save_audio(self,audio_path,audio):
        with open(audio_path, "wb") as out:
            out.write(audio)
            print("audio succesfully saved to ttsAudio folder.")
    
    def parse_text_turkish(self,text):
        nlp = stanza.Pipeline('tr')
        doc = nlp(text)

        max_chunk_size = 50  
        chunks = []           
        current_chunk = ""      

        for sent in doc.sentences:
            if len(current_chunk) + len(sent.text) > max_chunk_size:
                chunks.append(current_chunk.strip())
                current_chunk = sent.text 
            else:
                current_chunk += " " + sent.text 

        if current_chunk:
            chunks.append(current_chunk.strip())
        
        return chunks
        
    
    def parse_text(self,text):
        nlp = spacy.load("en_core_web_sm")

        doc = nlp(text)

        max_chunk_size = 3500  
        chunks = []           
        current_chunk = ""      

        for sent in doc.sents:
            if len(current_chunk) + len(sent.text) > max_chunk_size:
                chunks.append(current_chunk.strip())
                current_chunk = sent.text 
            else:
                current_chunk += " " + sent.text 

        if current_chunk:
            chunks.append(current_chunk.strip())
        
        return chunks

    def vocalize_text(self,text):
        client = texttospeech.TextToSpeechClient()

        synthesis_input = texttospeech.SynthesisInput(text=text)

        voice = texttospeech.VoiceSelectionParams(
            language_code="en-US", 
            name=self.voice_name
            )
        

        audio_config = texttospeech.AudioConfig(
            audio_encoding=texttospeech.AudioEncoding.MP3,
            effects_profile_id=["small-bluetooth-speaker-class-device"],
            speaking_rate=1,
            pitch=1
            )

        response = client.synthesize_speech(
            input=synthesis_input,
            voice=voice, 
            audio_config=audio_config)

        return response

