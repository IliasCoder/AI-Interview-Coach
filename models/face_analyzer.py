import cv2
from deepface import DeepFace
import numpy as np

class FaceAnalyzer:
    def _init__(self):
        self.face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades+'haarcascade_frontalface_default.xml')

    def VideoAnalysis(self,video_path,sample_rate=30):
        """Analyze facial expression from video"""
        cap = cv2.VideoCapture(video_path)
        frame_count = 0
        emotions_over_time=[]

        while cap.isOpened():
            ret,frame=cap.read()
            if not ret:
                break

            #Sample every Nth frame
            if frame_count%sample_rate==0:
                try:
                    analysis = DeepFace.analyze(frame,actions=['emotion'],enforce_detection = False)
                    if isinstance(analysis,list):
                        analysis = analysis[0]
                    emotions_over_time.append(analysis['emotion'])
                except:
                    pass
            frame_count+=1
        cap.release()
        if not emotions_over_time:
            return None
        
        #Aggregate emotions
        avg_emotions={}
        for emotion in emotions_over_time[0].keys():
            avg_emotions[emotion]=np.mean([e[emotion] for e in emotions_over_time])
        
        dominant_emotion=max(avg_emotions,key=avg_emotions.get)
        return{
            'average_emotions':{k:round(v,2) for k,v in avg_emotions.items()},
            'dominant_emotion':dominant_emotion,
            'eye_contact_score':self.estimate_eye_contact(avg_emotions)
        }
    
    def estimate_eye_contact(self,emotions):
        """Estimate eye contact based on confidence emotions"""
        confident_emotions = emotions.get('happy',0)+emotions.get('neutral',0)
        return min(100,confident_emotions)

