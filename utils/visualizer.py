import plotly.graph_objects as go
import plotly.express as px


class Visualizer:
    @staticmethod
    def create_score_gauge(score,title):
        fig = go.Figure(go.Indicator(
            mode="gauge+number",
            value=score,
            title={'text':title},
            gauge={
                'axis': {'range': [0, 100]},
                'bar': {'color': "darkblue"},
                'steps': [
                    {'range': [0, 50], 'color': "lightgray"},
                    {'range': [50, 75], 'color': "gray"},
                    {'range': [75, 100], 'color': "lightgreen"}
                ],
                'threshold': {
                    'line': {'color': "red", 'width': 4},
                    'thickness': 0.75,
                    'value': 90
                }
            }

        ))
        fig.update_layout(height=250)
        return fig
    @staticmethod
    def create_emotion_bar(emotions):
        fig = px.bar(
            x=list(emotions.keys()),
            y=list(emotions.values()),
            labels={'x':'Emotion','y':'Confidence (%)'},
            title='Emotional Analysis'
        )
        return fig
    
    