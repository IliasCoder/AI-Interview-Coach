class FeedbackGenerator:
    def generate_report(self,speech_data,sentiment_data,face_data):
        #Compile comprehensive feedback
        feedback={
            'overall_score':self.calculate_overall_score(speech_data,sentiment_data),
            'strengths':[],
            'improvements':[],
            'detailed metrics':[]
        }
        #Feedback for speech
        if speech_data['filler_percentage']<5:
            feedback['strengths'].append("Excellent speech clarity with minimal filler words")
        else:
            feedback['improvements'].append(f"reduce filler words({speech_data['filler_percentage']}% of speech)")

        #Sentiment feedback
        if sentiment_data['label']=="POSITIVE":
            feedback['strengths'].append("Positive and enthusiatic tone")
        else:
            feedback['improvements'].append("Try to sound more positive and enthusiastic")
        
        #Facial feedback
        if face_data and face_data['dominant_emotion'] in ['happy','neutral']:
            feedback['strenghts'].append("Confident facial expression")
        elif face_data:
            feedback['improvements'].append("Work more on facial confidence")
        
        feedback['detailed metrics']={
            'Speech Clarity': speech_data['clarity_score'],
            'Emotional Confidence': sentiment_data['confidence_score'],
            'Eye Contact': face_data['eye_contact_score'] if face_data else 0
        }

        return feedback
    
    def calculate_ovetrall_score(self,speech_data,sentiment_data,face_data):
        scores=[
            speech_data['clarity_score']*0.4,
            sentiment_data['confidence_Score']*0.3,
            (face_data['eye_contact_score'] if face_data else 70)*0.3
        ]
        return round(sum(scores),1)
    