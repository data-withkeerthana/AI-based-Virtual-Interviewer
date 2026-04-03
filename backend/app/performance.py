from flask import Blueprint, request, jsonify, session
from config.database_sqlite import execute_query
import json
from datetime import datetime, timedelta
from typing import Dict, List
import logging

logger = logging.getLogger(__name__)

performance_bp = Blueprint('performance', __name__)

@performance_bp.route('/save-interview', methods=['POST'])
def save_interview_results():
    """Save interview results to database"""
    try:
        data = request.get_json()

        # Extract interview data
        role_name = data.get('role')
        duration_seconds = data.get('duration_seconds')
        questions_answered = data.get('questions_answered', 0)
        scores = data.get('scores', {})
        performance_data = data.get('performance_data', {})

        # Get role ID
        role_result = execute_query(
            "SELECT id FROM roles WHERE role_name = ?",
            (role_name,),
            fetch=True
        )

        if not role_result:
            return jsonify({'error': 'Role not found'}), 404

        role_id = role_result[0]['id']

        # Create interview session record
        execute_query(
            """INSERT INTO interview_sessions
               (user_id, role_id, difficulty, duration_seconds, questions_answered,
                overall_score, technical_score, behavioral_score, communication_score,
                content_accuracy_score, overall_rating, analysis_type, performance_data,
                completed_at)
               VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, datetime('now'))""",
            (
                1,  # Temporary user_id for testing
                role_id,
                'intermediate',
                duration_seconds,
                questions_answered,
                scores.get('overall_score'),
                scores.get('technical_score'),
                scores.get('behavioral_score'),
                scores.get('communication_score'),
                scores.get('content_accuracy_score'),
                scores.get('overall_rating'),
                scores.get('analysis_type', 'simplified_scoring'),
                json.dumps(performance_data)
            )
        )

        # Get the last inserted session ID
        session_id_result = execute_query(
            "SELECT LAST_INSERT_ID() as session_id",
            fetch=True
        )
        session_id = session_id_result[0]['session_id'] if session_id_result else None

        return jsonify({
            'success': True,
            'session_id': session_id,
            'message': 'Interview results saved successfully'
        }), 200

    except Exception as e:
        return jsonify({'error': 'Failed to save interview results', 'details': str(e)}), 500

@performance_bp.route('/statistics', methods=['GET'])
def get_performance_statistics():
    """Get comprehensive performance statistics"""
    try:
        # Get user_id from session or default to 1 for testing
        user_id = session.get('user_id', 1)

        # Get overall statistics
        overall_stats = execute_query(
            """SELECT
                COUNT(*) as total_interviews,
                AVG(overall_score) as avg_overall_score,
                AVG(technical_score) as avg_technical_score,
                AVG(behavioral_score) as avg_behavioral_score,
                AVG(communication_score) as avg_communication_score,
                AVG(content_accuracy_score) as avg_content_accuracy_score,
                MAX(overall_score) as best_score,
                MIN(overall_score) as lowest_score
               FROM interview_sessions
               WHERE user_id = ? AND completed_at IS NOT NULL""",
            (user_id,),
            fetch=True
        )

        # Get performance by role
        role_performance = execute_query(
            """SELECT
                r.role_name,
                COUNT(s.id) as interview_count,
                AVG(s.overall_score) as avg_score,
                MAX(s.overall_score) as best_score,
                AVG(s.duration_seconds) as avg_duration
               FROM interview_sessions s
               JOIN roles r ON s.role_id = r.id
               WHERE s.user_id = ? AND s.completed_at IS NOT NULL
               GROUP BY r.id, r.role_name
               ORDER BY avg_score DESC""",
            (user_id,),
            fetch=True
        )

        # Get recent performance trend (last 30 days)
        performance_trend = execute_query(
            """SELECT
                DATE(completed_at) as date,
                AVG(overall_score) as avg_score,
                COUNT(*) as interview_count
               FROM interview_sessions
               WHERE user_id = ?
                 AND completed_at >= datetime("now", "-30 days")
                 AND completed_at IS NOT NULL
               GROUP BY DATE(completed_at)
               ORDER BY date ASC""",
            (user_id,),
            fetch=True
        )

        # Get score distribution
        score_distribution = execute_query(
            """SELECT
                CASE
                    WHEN overall_score >= 90 THEN 'Excellent (90-100%%)'
                    WHEN overall_score >= 80 THEN 'Good (80-89%%)'
                    WHEN overall_score >= 70 THEN 'Average (70-79%%)'
                    WHEN overall_score >= 60 THEN 'Below Average (60-69%%)'
                    WHEN overall_score > 0 THEN 'Needs Improvement (1-59%%)'
                    ELSE 'Insufficient (0%%)'
                END as score_range,
                COUNT(*) as count
               FROM interview_sessions
               WHERE user_id = ? AND completed_at IS NOT NULL
               GROUP BY score_range
               ORDER BY MIN(overall_score) DESC""",
            (user_id,),
            fetch=True
        )

        # Get recent interviews
        recent_interviews = execute_query(
            """SELECT
                r.role_name,
                s.overall_score,
                s.overall_rating,
                s.duration_seconds,
                s.questions_answered,
                s.completed_at
               FROM interview_sessions s
               JOIN roles r ON s.role_id = r.id
               WHERE s.user_id = ? AND s.completed_at IS NOT NULL
               ORDER BY s.completed_at DESC
               LIMIT 10""",
            (user_id,),
            fetch=True
        )

        return jsonify({
            'overall_stats': overall_stats[0] if overall_stats else {},
            'role_performance': role_performance or [],
            'performance_trend': performance_trend or [],
            'score_distribution': score_distribution or [],
            'recent_interviews': recent_interviews or []
        }), 200

    except Exception as e:
        return jsonify({'error': 'Failed to get performance statistics', 'details': str(e)}), 500

@performance_bp.route('/detailed-scores', methods=['GET'])
def get_detailed_scores():
    """Get detailed score breakdown for charts"""
    try:
        # Get user_id from session or default to 1 for testing
        user_id = session.get('user_id', 1)

        # Get detailed score breakdown
        detailed_scores = execute_query(
            """SELECT
                s.completed_at,
                r.role_name,
                s.technical_score,
                s.behavioral_score,
                s.communication_score,
                s.content_accuracy_score,
                s.overall_score
               FROM interview_sessions s
               JOIN roles r ON s.role_id = r.id
               WHERE s.user_id = ?
                 AND s.completed_at IS NOT NULL
                 AND s.completed_at >= datetime("now", "-90 days")
               ORDER BY s.completed_at ASC""",
            (user_id,),
            fetch=True
        )

        return jsonify({
            'detailed_scores': detailed_scores or []
        }), 200

    except Exception as e:
        return jsonify({'error': 'Failed to get detailed scores', 'details': str(e)}), 500

@performance_bp.route('/improvement-suggestions', methods=['GET'])
def get_improvement_suggestions():
    """Get personalized improvement suggestions based on performance"""
    try:
        # Get user_id from session or default to 1 for testing
        user_id = session.get('user_id', 1)

        # Get average scores by category
        category_scores = execute_query(
            """SELECT
                AVG(technical_score) as avg_technical,
                AVG(behavioral_score) as avg_behavioral,
                AVG(communication_score) as avg_communication,
                AVG(content_accuracy_score) as avg_content_accuracy,
                COUNT(*) as total_interviews
               FROM interview_sessions
               WHERE user_id = ?
                 AND completed_at IS NOT NULL
                 AND completed_at >= datetime("now", "-30 days")""",
            (user_id,),
            fetch=True
        )

        suggestions = []

        if category_scores and category_scores[0]['total_interviews'] > 0:
            scores = category_scores[0]

            # Generate suggestions based on lowest scoring areas
            if scores['avg_technical'] and scores['avg_technical'] < 60:
                suggestions.append({
                    'category': 'Technical Skills',
                    'priority': 'high',
                    'suggestion': 'Focus on strengthening your technical knowledge. Review fundamental concepts and practice coding problems.',
                    'score': round(scores['avg_technical'], 1)
                })

            if scores['avg_behavioral'] and scores['avg_behavioral'] < 60:
                suggestions.append({
                    'category': 'Behavioral Skills',
                    'priority': 'high',
                    'suggestion': 'Work on your confidence and composure during interviews. Practice common behavioral questions.',
                    'score': round(scores['avg_behavioral'], 1)
                })

            if scores['avg_communication'] and scores['avg_communication'] < 60:
                suggestions.append({
                    'category': 'Communication',
                    'priority': 'medium',
                    'suggestion': 'Improve your communication clarity. Practice explaining concepts in simple terms.',
                    'score': round(scores['avg_communication'], 1)
                })

            if scores['avg_content_accuracy'] and scores['avg_content_accuracy'] < 60:
                suggestions.append({
                    'category': 'Content Accuracy',
                    'priority': 'high',
                    'suggestion': 'Focus on providing more accurate and complete answers. Take time to understand questions fully.',
                    'score': round(scores['avg_content_accuracy'], 1)
                })

        # Add general suggestions if no specific areas identified
        if not suggestions:
            suggestions.append({
                'category': 'General',
                'priority': 'medium',
                'suggestion': 'Continue practicing regularly to maintain your interview skills.',
                'score': None
            })

        return jsonify({
            'suggestions': suggestions,
            'analysis_period': '30 days'
        }), 200

    except Exception as e:
        return jsonify({'error': 'Failed to get improvement suggestions', 'details': str(e)}), 500

def save_interview_performance(session_id: str, final_report: Dict, total_questions: int, total_duration_seconds: int = None) -> Dict:
    """
    Automatically save interview performance data when an interview is completed.
    This function is called from the live interview completion workflow.

    Args:
        session_id: The interview session ID
        final_report: The analysis report from the interview completion
        total_questions: Number of questions answered
        total_duration_seconds: Duration of the interview in seconds

    Returns:
        Dict with success status and session_id
    """
    try:
        logger.info(f'Saving performance data for session {session_id}')

        # Get session details including role information
        session_data = execute_query(
            """SELECT s.user_id, s.role_id, r.role_name
               FROM interview_sessions s
               JOIN roles r ON s.role_id = r.id
               WHERE s.session_id = ?""",
            (session_id,),
            fetch=True
        )

        if not session_data:
            logger.error(f'Session {session_id} not found')
            return {'success': False, 'error': 'Session not found'}

        session_info = session_data[0]
        user_id = session_info['user_id']
        role_id = session_info['role_id']
        role_name = session_info['role_name']

        # Extract scores from final_report
        overall_performance = final_report.get('overall_performance', {})
        scores = {
            'overall_score': overall_performance.get('overall_score', 0),
            'technical_score': overall_performance.get('technical_score', 0),
            'behavioral_score': overall_performance.get('behavioral_score', 0),
            'communication_score': overall_performance.get('communication_score', 0),
            'content_accuracy_score': overall_performance.get('content_accuracy_score', 0),
            'overall_rating': overall_performance.get('overall_rating', 'Unknown'),
            'analysis_type': overall_performance.get('analysis_type', 'automated')
        }

        # Update the interview_sessions table with the performance data
        execute_query(
            """UPDATE interview_sessions
               SET duration_seconds = ?, questions_answered = ?,
                   overall_score = ?, technical_score = ?, behavioral_score = ?,
                   communication_score = ?, content_accuracy_score = ?,
                   overall_rating = ?, analysis_type = ?, performance_data = ?
               WHERE session_id = ?""",
            (
                total_duration_seconds,
                total_questions,
                scores.get('overall_score'),
                scores.get('technical_score'),
                scores.get('behavioral_score'),
                scores.get('communication_score'),
                scores.get('content_accuracy_score'),
                scores.get('overall_rating'),
                scores.get('analysis_type'),
                json.dumps(final_report),
                session_id
            )
        )

        logger.info(f'Performance data saved successfully for session {session_id}')
        logger.info(f'Scores: Overall={scores["overall_score"]}, Technical={scores["technical_score"]}, '
                   f'Behavioral={scores["behavioral_score"]}, Communication={scores["communication_score"]}')

        return {
            'success': True,
            'session_id': session_id,
            'role': role_name,
            'scores_saved': scores
        }

    except Exception as e:
        logger.error(f'Failed to save performance data for session {session_id}: {e}')
        return {'success': False, 'error': str(e)}