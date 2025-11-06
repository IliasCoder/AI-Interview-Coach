from transformers import pipline
import numpy as np

class SentimentAnalyzer:
    def __init__(self):
        self.sentiment_pipeline = pipline("sentiment-analysis",
                                          model="distilbert-base-uncased-finetuned-sst-2-english")
        self.emotion_pipeline = pipline("text-classification",
                                        model="j-hartmann/emotion-english-distilroberta-base",top_k=None)
        
    def analyze_sentiment(self,text):
        #Analyze overall sentiment
        result = self.sentiment_pipeline(text[:512])[0] #Trunctuate for model limits
        return {
            'label':result['label'],
            'confidence':round(result['score']*100,2)

        }
    def analyze_emotions(self,text):
        #Detect sentiment in speech
        emotions = self.emotion_pipeline(text[:512])[0]
        emotion_dict={e['label']: round(e['score']*100,2) for e in emotions}
        dominant_emotion = max(emotion_dict,key=emotion_dict.get)
        return{
            'emotion':emotion_dict,
            'dominant_emotion':dominant_emotion,
            'confidence_score':self.calculate_confidence(emotion_dict)
        }

    def calculate_confidence(self,emotions):
        positive_emotions = ['joy','surprise']
        confidence = sum(emotions.get(e,0) for e in positive_emotions)
        return min(100,confidence)
    
    
