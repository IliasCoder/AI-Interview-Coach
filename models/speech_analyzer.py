import whisper
import re
from collections import Counter

class SpeechAnalyzer:
    def __init__(self):
        self.model = whisper.load_model("base")
        self.filler_words=['um','uh','like','you know','so','actually','basically']
    
    def transcribe(self,audio_path):
        #Transcribing audio to text
        result = self.model.transcribe(audio_path)
        return result['text']

    def analyze_speech_patterns(self,text):
        #Detect filler words and calculate speech metrics
        text_lower = text.lower()
        words = text_lower.split()
        #Counting the filler words
        filler_count={}
        for filler in self.filler_words:
            count = text_lower.count(filler)
            if count>0:
                filler_count[filler] = count

        #Calculate metrics
        total_words = len(words)
        total_fillers = sum(filler_count.values())
        filler_percentage  =(total_fillers/total_words * 100) if total_words>0 else 0
        return{
            'transcript':text,
            'total_words':total_words,
            'filler_words':filler_count,
            'total_fillers':total_fillers,
            'filler_percentage':round(filler_percentage,2),
            'clarity_score':max(0,100-filler_percentage * 2)
        }