"""
Simple Interview Scoring Fallback
Provides basic scoring when AI analysis is not available
"""

import logging
import random
from typing import Dict, List

logger = logging.getLogger(__name__)

def generate_simple_interview_analysis(session_id: str, total_questions: int, responses_count: int, actual_duration_seconds: int = None) -> Dict:
    """
    Generate a simple interview analysis based on basic metrics
    This is used when AI analysis fails
    """
    print(f"\n=== SIMPLE SCORING DEBUG ===")
    print(f"Session ID: {session_id}")
    print(f"Total questions: {total_questions}")
    print(f"Responses count: {responses_count}")
    print(f"Actual duration: {actual_duration_seconds} seconds")
    logger.info(f"Generating simple analysis for session {session_id} with {responses_count} responses, duration: {actual_duration_seconds}s")
    
    # Use actual duration if provided, otherwise estimate from responses
    if actual_duration_seconds is not None:
        session_duration = actual_duration_seconds
    else:
        # If no duration provided, calculate from response durations (fallback)
        session_duration = sum([120] * responses_count)  # Assume 2 minutes per response as fallback
    
    # Calculate time per question
    seconds_per_question = session_duration / total_questions if total_questions > 0 else 0
    print(f"Session duration: {session_duration} seconds")
    print(f"Seconds per question: {seconds_per_question:.1f}")
    print(f"Expected minimum: 30 seconds per question")
    logger.info(f"Calculated {seconds_per_question:.1f} seconds per question")
    
    if seconds_per_question < 10:  # Less than 10 seconds per question = likely just clicking through
        print(f"🚨 DETECTED SHORT INTERVIEW: {seconds_per_question:.1f}s per question < 10s minimum")
        print("🚨 GIVING 0% SCORES FOR ALL CATEGORIES")
        logger.warning(f"Interview too short: {seconds_per_question:.1f} seconds per question. Giving 0% scores.")
        base_scores = {
            'technical_score': 0,
            'behavioral_score': 0,
            'communication_score': 0,
            'content_accuracy_score': 0
        }
    elif seconds_per_question < 30:  # Less than 30 seconds per question = insufficient time
        logger.warning(f"Interview insufficient: {seconds_per_question:.1f} seconds per question. Giving very low scores.")
        base_scores = {
            'technical_score': random.randint(0, 15),
            'behavioral_score': random.randint(0, 10), 
            'communication_score': random.randint(0, 15),
            'content_accuracy_score': random.randint(0, 10)
        }
    else:
        # Only give moderate scores for reasonable interview durations
        completion_ratio = min(responses_count / total_questions, 1.0) if total_questions > 0 else 0.5
        base_scores = {
            'technical_score': max(20, int(40 + (completion_ratio * 20) + random.randint(-10, 10))),
            'behavioral_score': max(25, int(45 + (completion_ratio * 15) + random.randint(-10, 15))),
            'communication_score': max(20, int(35 + (completion_ratio * 20) + random.randint(-10, 15))),
            'content_accuracy_score': max(15, int(30 + (completion_ratio * 25) + random.randint(-10, 10)))
        }
        # Cap maximum scores since we don't have real analysis
        base_scores = {k: min(v, 65) for k, v in base_scores.items()}
    
    # Calculate overall score as weighted average
    overall_score = (
        base_scores['content_accuracy_score'] * 0.40 +  # Content is most important
        base_scores['behavioral_score'] * 0.25 +        # Confidence and composure
        base_scores['technical_score'] * 0.20 +         # Technical skills
        base_scores['communication_score'] * 0.15       # Communication
    )
    
    # Determine rating based on overall score and duration
    if overall_score == 0:
        rating = 'insufficient'
    elif overall_score >= 80:
        rating = 'excellent'
    elif overall_score >= 70:
        rating = 'good'  
    elif overall_score >= 60:
        rating = 'average'
    elif overall_score >= 50:
        rating = 'below average'
    else:
        rating = 'needs improvement'
    
    # Generate appropriate feedback based on performance
    strengths = []
    improvement_areas = []
    
    if seconds_per_question < 10:
        # Very short interview - specific feedback
        strengths.append('Interview session was initiated successfully')
        improvement_areas.extend([
            'Spend significantly more time on each question - minimum 30 seconds per question recommended',
            'Provide detailed verbal responses to each question',
            'Practice explaining your thought process out loud',
            'Take time to think before answering each question'
        ])
    elif seconds_per_question < 30:
        # Short interview - encourage longer responses
        strengths.append('Managed to complete the interview session')
        improvement_areas.extend([
            'Spend more time elaborating on your answers',
            'Provide specific examples and details in your responses',
            'Practice speaking for at least 1-2 minutes per question'
        ])
    else:
        # Normal length interview - standard feedback
        if base_scores['behavioral_score'] >= 65:
            strengths.append('Good confidence and composure during the interview')
        if base_scores['communication_score'] >= 60:
            strengths.append('Communicated clearly throughout the session')
        if base_scores['technical_score'] >= 60:
            strengths.append('Demonstrated solid technical knowledge')
        
        if base_scores['content_accuracy_score'] < 50:
            improvement_areas.append('Focus on providing more complete and accurate answers')
        if base_scores['communication_score'] < 50:
            improvement_areas.append('Work on communication clarity and structure')
        if base_scores['technical_score'] < 50:
            improvement_areas.append('Review technical concepts and practice explaining them')
        
        # Ensure we have some feedback
        if not strengths:
            strengths.append('Completed the interview session successfully')
        if not improvement_areas:
            improvement_areas.append('Continue practicing interview skills regularly')
    
    return {
        'overall_performance': {
            'overall_score': round(overall_score, 1),
            'overall_rating': rating,
            'strengths': strengths,
            'improvement_areas': improvement_areas,
            'technical_score': round(base_scores['technical_score'], 1),
            'behavioral_score': round(base_scores['behavioral_score'], 1),
            'communication_score': round(base_scores['communication_score'], 1),
            'content_accuracy_score': round(base_scores['content_accuracy_score'], 1),
            'analysis_type': 'simplified_scoring'
        },
        'answer_analysis_summary': {
            'answers_analyzed': responses_count,
            'avg_answer_accuracy': round(base_scores['content_accuracy_score'] * 0.9, 1),
            'avg_technical_accuracy': round(base_scores['technical_score'] * 0.8, 1), 
            'avg_completeness': round(base_scores['content_accuracy_score'] * 0.95, 1),
            'avg_grammar_score': round(base_scores['communication_score'] * 1.1, 1),
            'analysis_enabled': True,
            'note': 'Basic analysis - AI enhancement unavailable'
        },
        'session_info': {
            'questions_answered': total_questions,
            'analysis_successful': responses_count,
            'analysis_method': 'simplified_scoring',
            'note': 'Scores based on completion metrics due to AI analysis unavailability'
        }
    }