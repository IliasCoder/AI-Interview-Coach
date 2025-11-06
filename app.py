import streamlit as st
import tempfile
import os
from models.speech_analyzer import SpeechAnalyzer
from models.sentiment_analyzer import SentimentAnalyzer
from models.face_analyzer import FaceAnalyzer
from utils.feedback_generator import FeedbackGenerator
from utils.visualizer import Visualizer

st.set_page_config(page_title='AI Interview Coach',page_icon="",layout="wide")

#Initialize the models

@st.cache_resource

def load_models():
    return{
        'speech':SpeechAnalyzer(),
        'sentiment':SpeechAnalyzer(),
        'face':FaceAnalyzer(),
        'feedback':FeedbackGenerator(),
        'Visualizer':Visualizer()
    }

models=load_models()

#UI 
st.title("Your Coach")
st.markdown("**Practice interviews with real-time AI feedback on speech, sentiment, and body language**")

tab1, tab2 = st.tabs(["Record and analyze"],["View Results"])

with tab1:
    st.subheader("Upload your interview recording")
    col1,col2=st.columns(2)

    with col1:
        audio_file=st.file_uploader("Upload Audio (MP3/WAV)", type=['mp3', 'wav', 'm4a'])
    
    with col2:
        video_file = st.file_uploader("Upload Video file MP4 (Optional)",type=['mp4','avi','mov'])

    if st.button("🚀 Analyze Interview", type="primary"):
        if not audio_file:
            st.error("Please upload an audio file")
        else:
            with st.spinner("Analyzing your interview... This may take 1-2 minutes"):
                # Save audio temporarily
                with tempfile.NamedTemporaryFile(delete=False, suffix='.wav') as tmp_audio:
                    tmp_audio.write(audio_file.read())
                    audio_path = tmp_audio.name
                
                # Speech analysis
                st.info("🎤 Analyzing speech patterns...")
                speech_results = models['speech'].analyze_speech_patterns(
                    models['speech'].transcribe(audio_path)
                )
                
                # Sentiment analysis
                st.info("💭 Analyzing sentiment and emotions...")
                sentiment_results = models['sentiment'].analyze_sentiment(speech_results['transcript'])
                emotion_results = models['sentiment'].analyze_emotions(speech_results['transcript'])
                
                # Face analysis (if video provided)
                face_results = None
                if video_file:
                    st.info("😊 Analyzing facial expressions...")
                    with tempfile.NamedTemporaryFile(delete=False, suffix='.mp4') as tmp_video:
                        tmp_video.write(video_file.read())
                        video_path = tmp_video.name
                    face_results = models['face'].VideoAnalysis(video_path)
                    os.unlink(video_path)
                
                # Generate feedback
                sentiment_data = {**sentiment_results, **emotion_results}
                feedback = models['feedback'].generate_report(
                    speech_results, sentiment_data, face_results or {'eye_contact_score': 70}
                )
                
                # Store in session
                st.session_state['results'] = {
                    'speech': speech_results,
                    'sentiment': sentiment_data,
                    'face': face_results,
                    'feedback': feedback
                }
                
                os.unlink(audio_path)
                st.success("✅ Analysis complete! Check the 'View Results' tab")

with tab2:
    if 'results' in st.session_state:
        results = st.session_state['results']
        feedback = results['feedback']
        
        # Overall Score
        st.metric("🏆 Overall Interview Score", f"{feedback['overall_score']}/100")
        
        # Detailed Metrics
        st.subheader("📊 Detailed Metrics")
        cols = st.columns(3)
        for i, (metric, score) in enumerate(feedback['detailed_metrics'].items()):
            with cols[i]:
                st.plotly_chart(
                    models['viz'].create_score_gauge(score, metric),
                    use_container_width=True
                )
        
        # Feedback
        col1, col2 = st.columns(2)
        with col1:
            st.success("**✅ Strengths**")
            for strength in feedback['strengths']:
                st.write(f"• {strength}")
        
        with col2:
            st.warning("**💡 Areas for Improvement**")
            for improvement in feedback['improvements']:
                st.write(f"• {improvement}")
        
        # Transcript
        with st.expander("📝 View Transcript"):
            st.write(results['speech']['transcript'])
        
        # Emotion Chart
        if results['sentiment']['emotions']:
            st.plotly_chart(
                models['viz'].create_emotion_bar(results['sentiment']['emotions']),
                use_container_width=True
            )
    else:
        st.info("👈 Upload and analyze an interview recording to see results here")