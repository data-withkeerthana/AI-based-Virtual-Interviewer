"""
Video Analysis Module for Interview Tool
Analyzes facial expressions, confidence, and engagement using DeepFace
"""

import cv2
import numpy as np
import os
from deepface import DeepFace
import logging
from typing import Dict, List, Optional, Tuple
import json

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class VideoAnalyzer:
    """
    Analyzes video recordings for facial expressions, emotions, and engagement metrics
    """
    
    def __init__(self):
        self.emotions = ['angry', 'disgust', 'fear', 'happy', 'sad', 'surprise', 'neutral']
        self.engagement_metrics = {}
        
    def analyze_frame(self, frame: np.ndarray) -> Dict:
        """
        Analyze a single video frame for emotions and facial attributes
        
        Args:
            frame: Video frame as numpy array
            
        Returns:
            Dict containing analysis results
        """
        try:
            # Analyze emotions, age, gender, and race
            result = DeepFace.analyze(
                frame, 
                actions=['emotion', 'age', 'gender', 'race'],
                enforce_detection=False
            )
            
            if isinstance(result, list):
                result = result[0]
            
            # Extract confidence and nervousness indicators
            emotions = result.get('emotion', {})
            dominant_emotion = result.get('dominant_emotion', 'neutral')
            
            # Calculate confidence score (inverse of negative emotions)
            negative_emotions = ['angry', 'fear', 'sad']
            negative_score = sum(emotions.get(emotion, 0) for emotion in negative_emotions)
            confidence_score = max(0, 100 - negative_score)
            
            # Calculate nervousness (fear + anxiety indicators)
            nervousness_score = emotions.get('fear', 0) + emotions.get('sad', 0) * 0.3
            
            # Calculate engagement (happiness + surprise vs neutral)
            engagement_score = (emotions.get('happy', 0) + emotions.get('surprise', 0) * 0.5) - emotions.get('neutral', 0) * 0.3
            engagement_score = max(0, min(100, engagement_score))
            
            # Detect anxiety/discomfort patterns
            anxiety_indicators = {
                'high_fear': emotions.get('fear', 0) > 30,
                'high_sadness': emotions.get('sad', 0) > 25,
                'low_happiness': emotions.get('happy', 0) < 10,
                'high_neutral': emotions.get('neutral', 0) > 70
            }
            
            anxiety_score = sum(anxiety_indicators.values()) * 25  # 0-100 scale
            
            return {
                'timestamp': None,  # Will be set by caller
                'emotions': emotions,
                'dominant_emotion': dominant_emotion,
                'confidence_score': round(confidence_score, 2),
                'nervousness_score': round(nervousness_score, 2),
                'engagement_score': round(engagement_score, 2),
                'anxiety_score': round(anxiety_score, 2),
                'age': result.get('age', 0),
                'gender': result.get('dominant_gender', 'unknown'),
                'face_detected': True
            }
            
        except Exception as e:
            logger.warning(f"Frame analysis failed: {e}")
            return {
                'timestamp': None,
                'emotions': {},
                'dominant_emotion': 'unknown',
                'confidence_score': 50.0,  # Neutral default
                'nervousness_score': 0.0,
                'engagement_score': 50.0,
                'anxiety_score': 0.0,
                'age': 0,
                'gender': 'unknown',
                'face_detected': False
            }
    
    def analyze_video_file(self, video_path: str, sample_rate: int = 30) -> Dict:
        """
        Analyze complete video file for interview metrics
        
        Args:
            video_path: Path to video file
            sample_rate: Analyze every Nth frame (default: 30 = 1 per second at 30fps)
            
        Returns:
            Dict containing comprehensive analysis results
        """
        if not os.path.exists(video_path):
            logger.error(f"Video file not found: {video_path}")
            return self._get_default_analysis()
        
        cap = cv2.VideoCapture(video_path)
        
        if not cap.isOpened():
            logger.error(f"Cannot open video file: {video_path}")
            return self._get_default_analysis()
        
        fps = cap.get(cv2.CAP_PROP_FPS)
        total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        duration = total_frames / fps if fps > 0 else 0
        
        logger.info(f"Analyzing video: {duration:.1f}s, {total_frames} frames, {fps:.1f} FPS")
        
        frame_analyses = []
        frame_count = 0
        
        while True:
            ret, frame = cap.read()
            if not ret:
                break
                
            # Sample frames at specified rate
            if frame_count % sample_rate == 0:
                timestamp = frame_count / fps if fps > 0 else 0
                analysis = self.analyze_frame(frame)
                analysis['timestamp'] = timestamp
                frame_analyses.append(analysis)
                
            frame_count += 1
            
            # Progress logging
            if frame_count % (sample_rate * 10) == 0:
                progress = (frame_count / total_frames) * 100
                logger.info(f"Analysis progress: {progress:.1f}%")
        
        cap.release()
        
        if not frame_analyses:
            logger.warning("No frames analyzed successfully")
            return self._get_default_analysis()
        
        # Calculate overall metrics
        return self._calculate_overall_metrics(frame_analyses, duration)
    
    def _calculate_overall_metrics(self, analyses: List[Dict], duration: float) -> Dict:
        """
        Calculate overall interview performance metrics from frame analyses
        """
        valid_analyses = [a for a in analyses if a['face_detected']]
        
        if not valid_analyses:
            return self._get_default_analysis()
        
        # Calculate averages
        avg_confidence = np.mean([a['confidence_score'] for a in valid_analyses])
        avg_nervousness = np.mean([a['nervousness_score'] for a in valid_analyses])
        avg_engagement = np.mean([a['engagement_score'] for a in valid_analyses])
        avg_anxiety = np.mean([a['anxiety_score'] for a in valid_analyses])
        
        # Calculate emotion distribution
        emotion_totals = {}
        for emotion in self.emotions:
            emotion_totals[emotion] = np.mean([
                a['emotions'].get(emotion, 0) for a in valid_analyses
            ])
        
        # Detect patterns
        confidence_trend = self._calculate_trend([a['confidence_score'] for a in valid_analyses])
        nervousness_trend = self._calculate_trend([a['nervousness_score'] for a in valid_analyses])
        
        # Calculate face detection rate
        face_detection_rate = len(valid_analyses) / len(analyses) * 100
        
        # Performance assessment
        overall_performance = self._assess_performance(
            avg_confidence, avg_nervousness, avg_engagement, avg_anxiety
        )
        
        return {
            'video_duration': duration,
            'frames_analyzed': len(analyses),
            'face_detection_rate': round(face_detection_rate, 2),
            'overall_metrics': {
                'confidence_score': round(avg_confidence, 2),
                'nervousness_score': round(avg_nervousness, 2),
                'engagement_score': round(avg_engagement, 2),
                'anxiety_score': round(avg_anxiety, 2),
                'performance_rating': overall_performance['rating'],
                'performance_notes': overall_performance['notes']
            },
            'emotion_analysis': {
                emotion: round(score, 2) for emotion, score in emotion_totals.items()
            },
            'trends': {
                'confidence_trend': confidence_trend,
                'nervousness_trend': nervousness_trend
            },
            'detailed_analysis': valid_analyses[-10:]  # Last 10 frame analyses
        }
    
    def _calculate_trend(self, values: List[float]) -> str:
        """Calculate if values are increasing, decreasing, or stable"""
        if len(values) < 3:
            return 'stable'
        
        # Linear regression to find trend
        x = np.arange(len(values))
        slope = np.polyfit(x, values, 1)[0]
        
        if slope > 2:
            return 'increasing'
        elif slope < -2:
            return 'decreasing'
        else:
            return 'stable'
    
    def _assess_performance(self, confidence: float, nervousness: float, 
                          engagement: float, anxiety: float) -> Dict:
        """
        Assess overall interview performance based on metrics
        """
        # Scoring algorithm
        score = (confidence * 0.3 + engagement * 0.3 + 
                (100 - nervousness) * 0.2 + (100 - anxiety) * 0.2)
        
        if score >= 80:
            rating = 'excellent'
            notes = ['High confidence', 'Good engagement', 'Composed demeanor']
        elif score >= 70:
            rating = 'good'
            notes = ['Generally confident', 'Adequate engagement', 'Minor nervousness']
        elif score >= 60:
            rating = 'average'
            notes = ['Moderate confidence', 'Variable engagement', 'Some anxiety visible']
        else:
            rating = 'needs_improvement'
            notes = ['Low confidence', 'Poor engagement', 'High anxiety levels']
        
        # Add specific recommendations
        if nervousness > 40:
            notes.append('Consider relaxation techniques')
        if engagement < 40:
            notes.append('Work on maintaining eye contact and active listening')
        if anxiety > 50:
            notes.append('Practice interview scenarios to reduce anxiety')
        
        return {
            'rating': rating,
            'score': round(score, 2),
            'notes': notes
        }
    
    def _get_default_analysis(self) -> Dict:
        """Return default analysis when video processing fails"""
        return {
            'video_duration': 0,
            'frames_analyzed': 0,
            'face_detection_rate': 0,
            'overall_metrics': {
                'confidence_score': 50.0,
                'nervousness_score': 0.0,
                'engagement_score': 50.0,
                'anxiety_score': 0.0,
                'performance_rating': 'unknown',
                'performance_notes': ['Video analysis failed']
            },
            'emotion_analysis': {emotion: 0.0 for emotion in self.emotions},
            'trends': {
                'confidence_trend': 'stable',
                'nervousness_trend': 'stable'
            },
            'detailed_analysis': []
        }

def analyze_interview_video(video_path: str) -> Dict:
    """
    Convenience function to analyze interview video
    
    Args:
        video_path: Path to the interview video file
        
    Returns:
        Dict containing complete video analysis
    """
    analyzer = VideoAnalyzer()
    return analyzer.analyze_video_file(video_path)

if __name__ == "__main__":
    # Test the analyzer
    test_video = "test_video.mp4"
    if os.path.exists(test_video):
        result = analyze_interview_video(test_video)
        print(json.dumps(result, indent=2))
    else:
        print("No test video found")