"""
Lightweight Video Analysis Module
Provides basic video analysis without heavy AI dependencies
"""

import os
import subprocess
import logging
from typing import Dict, Optional

logger = logging.getLogger(__name__)

def analyze_video_basic(video_file_path: str) -> Dict:
    """
    Analyze video file using basic techniques

    Args:
        video_file_path: Path to the video file

    Returns:
        Dictionary with basic video analysis
    """
    try:
        # Get basic video information
        duration = get_video_duration(video_file_path)
        file_size = os.path.getsize(video_file_path)
        file_size_mb = file_size / (1024 * 1024)

        # Estimate quality based on duration and file size
        if duration > 0:
            bitrate_estimate = (file_size * 8) / duration  # bits per second
            video_quality = min(100, max(0, (bitrate_estimate - 100000) / 10000))  # Rough quality score
        else:
            video_quality = 50

        # Basic behavioral indicators based on file characteristics
        engagement_score = estimate_engagement(duration, file_size)
        confidence_score = estimate_confidence(duration, video_quality)

        return {
            'overall_metrics': {
                'confidence_score': confidence_score,
                'engagement_score': engagement_score,
                'professionalism_score': min(95, confidence_score + engagement_score) / 2,
                'video_quality_score': video_quality
            },
            'confidence_score': confidence_score,
            'behavioral_analysis': {
                'eye_contact_score': estimate_eye_contact(duration),
                'posture_score': 75 + (video_quality / 5),  # Assume good posture for decent quality
                'gestures_score': 70,  # Neutral assumption
                'overall_presence': 'confident' if confidence_score > 70 else 'moderate'
            },
            'engagement_metrics': {
                'attention_score': engagement_score,
                'response_length_appropriate': duration >= 30,
                'active_participation': True,
                'overall_engagement': engagement_score
            },
            'emotion_analysis': {
                'dominant_emotion': 'neutral',
                'emotion_stability': 85,
                'positive_emotions': 60,
                'stress_indicators': max(0, 100 - confidence_score)
            },
            'technical_analysis': {
                'video_duration': duration,
                'file_size_mb': round(file_size_mb, 2),
                'estimated_fps': 25,  # Assumption
                'resolution_quality': 'good' if video_quality > 60 else 'moderate'
            },
            'analysis_method': 'lightweight_basic'
        }

    except Exception as e:
        logger.error(f"Error in lightweight video analysis: {e}")
        return {
            'overall_metrics': {
                'confidence_score': 50,
                'engagement_score': 50,
                'professionalism_score': 50,
                'video_quality_score': 50
            },
            'confidence_score': 50,
            'behavioral_analysis': {
                'eye_contact_score': 50,
                'posture_score': 50,
                'gestures_score': 50,
                'overall_presence': 'moderate'
            },
            'engagement_metrics': {
                'attention_score': 50,
                'response_length_appropriate': True,
                'active_participation': True,
                'overall_engagement': 50
            },
            'emotion_analysis': {
                'dominant_emotion': 'neutral',
                'emotion_stability': 75,
                'positive_emotions': 50,
                'stress_indicators': 50
            },
            'technical_analysis': {
                'error': str(e)
            },
            'analysis_method': 'lightweight_basic_fallback'
        }

def get_video_duration(video_file_path: str) -> float:
    """
    Get duration of video file using ffprobe if available

    Args:
        video_file_path: Path to the video file

    Returns:
        Duration in seconds
    """
    try:
        # Try using ffprobe to get duration
        cmd = [
            'ffprobe',
            '-v', 'quiet',
            '-show_entries', 'format=duration',
            '-of', 'default=noprint_wrappers=1:nokey=1',
            video_file_path
        ]

        result = subprocess.run(cmd, capture_output=True, text=True, timeout=10)
        if result.returncode == 0 and result.stdout.strip():
            return float(result.stdout.strip())

    except (subprocess.TimeoutExpired, subprocess.CalledProcessError, FileNotFoundError, ValueError):
        pass

    # Fallback: estimate based on file size (very rough)
    try:
        file_size = os.path.getsize(video_file_path)
        # Rough estimate: 2MB per minute for typical video
        return max(30, file_size / (1024 * 1024 * 2) * 60)
    except:
        return 60  # Default fallback

def estimate_engagement(duration: float, file_size: int) -> float:
    """
    Estimate engagement based on response duration and file quality

    Args:
        duration: Video duration in seconds
        file_size: File size in bytes

    Returns:
        Engagement score (0-100)
    """
    base_engagement = 60  # Base level

    # Longer, thoughtful responses indicate higher engagement
    if duration >= 90:
        base_engagement += 25
    elif duration >= 60:
        base_engagement += 15
    elif duration >= 30:
        base_engagement += 5
    else:
        base_engagement -= 20  # Very short might indicate low engagement

    # Larger file size might indicate active gestures/movement (engagement)
    if file_size > 5000000:  # Greater than 5MB
        base_engagement += 10
    elif file_size > 2000000:  # Greater than 2MB
        base_engagement += 5

    return min(100, max(0, base_engagement))

def estimate_confidence(duration: float, video_quality: float) -> float:
    """
    Estimate confidence based on response characteristics

    Args:
        duration: Video duration in seconds
        video_quality: Video quality score

    Returns:
        Confidence score (0-100)
    """
    base_confidence = 65  # Base level

    # Appropriate length responses indicate confidence
    if 45 <= duration <= 180:  # Sweet spot
        base_confidence += 15
    elif 30 <= duration < 45:
        base_confidence += 5
    elif duration < 20:
        base_confidence -= 25  # Very short indicates nervousness

    # Better quality might indicate better setup/preparation (confidence)
    base_confidence += video_quality * 0.2

    return min(100, max(0, base_confidence))

def estimate_eye_contact(duration: float) -> float:
    """
    Estimate eye contact score based on duration (longer = more comfortable)

    Args:
        duration: Video duration in seconds

    Returns:
        Eye contact score (0-100)
    """
    if duration >= 60:
        return 80  # Assume good eye contact for longer responses
    elif duration >= 30:
        return 70
    else:
        return 60  # Shorter responses might indicate nervousness

def analyze_interview_video_lightweight(video_file_path: str) -> Dict:
    """
    Main function for lightweight video analysis
    This is a drop-in replacement for the heavy AI version

    Args:
        video_file_path: Path to the video file

    Returns:
        Video analysis results
    """
    logger.info(f"Performing lightweight video analysis on {video_file_path}")
    return analyze_video_basic(video_file_path)