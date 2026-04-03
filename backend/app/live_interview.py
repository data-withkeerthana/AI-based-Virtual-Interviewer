"""
Live Interview API Blueprint
Handles live video interview sessions with real-time analysis
"""

from flask import Blueprint, request, jsonify, session
from config.database_sqlite import execute_query
import json
import os
import logging
from datetime import datetime
from typing import Dict, List

from utils.interview_session import get_interview_manager

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

live_interview_bp = Blueprint('live_interview', __name__)

@live_interview_bp.route('/start-session', methods=['POST'])
def start_interview_session():
    """
    Start a new live interview session
    """
    try:
        # For testing: if no user_id in session, use default user
        if 'user_id' not in session:
            logger.warning('No user_id in session, using default user for testing')
            # Get first user from database as default
            default_user = execute_query('SELECT id FROM users LIMIT 1', fetch=True)
            if default_user:
                session['user_id'] = default_user[0]['id']
                logger.info(f'Using default user_id: {session["user_id"]}')
            else:
                return jsonify({'error': 'No users in database and not authenticated'}), 401
        
        data = request.get_json()
        role = data.get('role', '')
        duration_minutes = data.get('duration_minutes', 5)

        logger.info(f'Starting interview session - Role: {role}, Duration: {duration_minutes} minutes')
        
        if not role:
            logger.error('No role provided in request')
            return jsonify({'error': 'Role is required'}), 400
        
        # Get questions for the role from database
        logger.info(f'Looking for role: "{role}"')
        role_record = execute_query(
            "SELECT id FROM roles WHERE role_name = ?",
            (role,),
            fetch=True
        )
        
        if not role_record:
            # Log available roles for debugging
            available_roles = execute_query("SELECT role_name FROM roles", fetch=True)
            available_role_names = [r['role_name'] for r in available_roles] if available_roles else []
            logger.error(f'Role "{role}" not found. Available roles: {available_role_names}')
            return jsonify({'error': f'Role "{role}" not found. Available roles: {available_role_names}'}), 404
        
        role_id = role_record[0]['id']
        
        # Calculate approximate number of questions based on duration
        # Assuming 2-3 minutes per question on average
        estimated_questions = max(1, duration_minutes // 2)

        # Fetch questions from database
        questions = execute_query(
            """SELECT id, question, answer
               FROM questions
               WHERE role_id = ?
               ORDER BY RANDOM()
               LIMIT ?""",
            (role_id, estimated_questions),
            fetch=True
        )
        
        if not questions:
            return jsonify({'error': 'No questions found for this role'}), 404
        
        # Format questions for interview session
        formatted_questions = []
        for q in questions:
            formatted_questions.append({
                'id': q['id'],
                'question': q['question'],
                'expected_answer': q['answer'],
                'category': 'technical',
                'expected_duration': 120  # 2 minutes default
            })
        
        # Start interview session
        interview_manager = get_interview_manager()
        session_id = interview_manager.start_interview_session(
            user_id=session['user_id'],
            role=role,
            questions=formatted_questions
        )
        
        # Store session in database
        execute_query(
            """INSERT INTO interview_sessions
               (user_id, role_id, duration_minutes, questions_asked, started_at, session_id)
               VALUES (?, ?, ?, ?, ?, ?)""",
            (session['user_id'], role_id, duration_minutes, json.dumps(formatted_questions),
             datetime.now(), session_id)
        )
        
        return jsonify({
            'success': True,
            'session_id': session_id,
            'role': role,
            'duration_minutes': duration_minutes,
            'total_questions': len(formatted_questions),
            'first_question': formatted_questions[0] if formatted_questions else None,
            'message': 'Interview session started successfully'
        }), 200
        
    except Exception as e:
        logger.error(f"Error starting interview session: {e}")
        return jsonify({'error': 'Failed to start interview session', 'details': str(e)}), 500

@live_interview_bp.route('/session-status/<session_id>', methods=['GET'])
def get_session_status(session_id):
    """
    Get current interview session status
    """
    try:
        if 'user_id' not in session:
            return jsonify({'error': 'Not authenticated'}), 401
        
        interview_manager = get_interview_manager()
        status = interview_manager.get_session_status(session_id)
        
        if not status:
            return jsonify({'error': 'Session not found'}), 404
        
        # Verify user owns this session
        if status['user_id'] != session['user_id']:
            return jsonify({'error': 'Unauthorized access to session'}), 403
        
        return jsonify({
            'success': True,
            'status': status
        }), 200
        
    except Exception as e:
        logger.error(f"Error getting session status: {e}")
        return jsonify({'error': 'Failed to get session status', 'details': str(e)}), 500

@live_interview_bp.route('/record-response', methods=['POST'])
def record_question_response():
    """
    Start recording response for current question
    """
    try:
        if 'user_id' not in session:
            return jsonify({'error': 'Not authenticated'}), 401
        
        data = request.get_json()
        session_id = data.get('session_id', '')
        question_index = data.get('question_index', 0)
        duration = data.get('duration', 120)  # Default 2 minutes
        
        if not session_id:
            return jsonify({'error': 'Session ID is required'}), 400
        
        interview_manager = get_interview_manager()
        
        # Verify session belongs to user
        status = interview_manager.get_session_status(session_id)
        if not status or status['user_id'] != session['user_id']:
            return jsonify({'error': 'Unauthorized access to session'}), 403
        
        # Start recording
        recording_result = interview_manager.record_question_response(
            session_id, question_index, duration
        )
        
        if 'error' in recording_result:
            return jsonify({
                'success': False,
                'error': recording_result['error']
            }), 400
        
        return jsonify({
            'success': True,
            'recording_info': recording_result,
            'message': 'Response recorded successfully'
        }), 200
        
    except Exception as e:
        logger.error(f"Error recording response: {e}")
        return jsonify({'error': 'Failed to record response', 'details': str(e)}), 500

@live_interview_bp.route('/analyze-response', methods=['POST'])
def analyze_question_response():
    """
    Analyze recorded response for current question
    """
    try:
        if 'user_id' not in session:
            return jsonify({'error': 'Not authenticated'}), 401
        
        data = request.get_json()
        session_id = data.get('session_id', '')
        question_index = data.get('question_index', 0)
        
        if not session_id:
            return jsonify({'error': 'Session ID is required'}), 400
        
        interview_manager = get_interview_manager()
        
        # Verify session belongs to user
        status = interview_manager.get_session_status(session_id)
        if not status or status['user_id'] != session['user_id']:
            return jsonify({'error': 'Unauthorized access to session'}), 403
        
        # Analyze response
        analysis_result = interview_manager.analyze_question_response(
            session_id, question_index
        )
        
        if 'error' in analysis_result:
            return jsonify({
                'success': False,
                'error': analysis_result['error']
            }), 400
        
        return jsonify({
            'success': True,
            'analysis': analysis_result,
            'message': 'Response analyzed successfully'
        }), 200
        
    except Exception as e:
        logger.error(f"Error analyzing response: {e}")
        return jsonify({'error': 'Failed to analyze response', 'details': str(e)}), 500

@live_interview_bp.route('/next-question', methods=['POST'])
def move_to_next_question():
    """
    Move to next question in the interview
    """
    try:
        if 'user_id' not in session:
            return jsonify({'error': 'Not authenticated'}), 401
        
        data = request.get_json()
        session_id = data.get('session_id', '')
        
        if not session_id:
            return jsonify({'error': 'Session ID is required'}), 400
        
        interview_manager = get_interview_manager()
        
        # Get current session status
        status = interview_manager.get_session_status(session_id)
        if not status or status['user_id'] != session['user_id']:
            return jsonify({'error': 'Unauthorized access to session'}), 403
        
        current_index = status['current_question_index']
        next_index = current_index + 1
        
        # Check if there are more questions
        if next_index >= status['total_questions']:
            return jsonify({
                'success': False,
                'message': 'No more questions available',
                'interview_complete': True
            }), 200
        
        # Update session to next question
        session_obj = interview_manager.active_sessions[session_id]
        session_obj.current_question_index = next_index
        
        # Get next question
        next_question = session_obj.questions[next_index]
        
        return jsonify({
            'success': True,
            'next_question_index': next_index,
            'next_question': {
                'id': next_question.id,
                'question': next_question.question,
                'category': next_question.category,
                'difficulty': next_question.difficulty,
                'expected_duration': next_question.expected_duration
            },
            'remaining_questions': status['total_questions'] - next_index - 1,
            'message': 'Moved to next question'
        }), 200
        
    except Exception as e:
        logger.error(f"Error moving to next question: {e}")
        return jsonify({'error': 'Failed to move to next question', 'details': str(e)}), 500

@live_interview_bp.route('/session-summary/<session_id>', methods=['GET'])
def get_interview_summary(session_id):
    """
    Get complete interview session summary and analysis
    """
    try:
        if 'user_id' not in session:
            return jsonify({'error': 'Not authenticated'}), 401
        
        interview_manager = get_interview_manager()
        
        # Verify session belongs to user
        status = interview_manager.get_session_status(session_id)
        if not status or status['user_id'] != session['user_id']:
            return jsonify({'error': 'Unauthorized access to session'}), 403
        
        # Get complete summary
        summary = interview_manager.get_session_summary(session_id)
        
        if 'error' in summary:
            return jsonify({
                'success': False,
                'error': summary['error']
            }), 400
        
        return jsonify({
            'success': True,
            'summary': summary
        }), 200
        
    except Exception as e:
        logger.error(f"Error getting session summary: {e}")
        return jsonify({'error': 'Failed to get session summary', 'details': str(e)}), 500

@live_interview_bp.route('/analyze-complete-interview', methods=['POST'])
def analyze_complete_interview():
    """
    Analyze all responses from a completed interview with real AI
    """
    print("\n" + "🚀"*50)
    print("📞 ANALYSIS ENDPOINT CALLED!")
    print("🚀"*50)

    try:
        session_id = request.form.get('session_id')
        total_questions = int(request.form.get('total_questions', 0))

        print(f"📋 Session ID: {session_id}")
        print(f"📋 Total questions: {total_questions}")
        
        if not session_id:
            return jsonify({'error': 'Session ID is required'}), 400
            
        if total_questions == 0:
            return jsonify({'error': 'No responses to analyze'}), 400
        
        logger.info(f'Analyzing complete interview for session {session_id} with {total_questions} responses')
        
        # Store uploaded files and analyze each response
        responses_analysis = []
        
        import tempfile
        import os
        
        # Try to import AI analysis modules, use lightweight fallback if they fail
        try:
            from utils.video_analyzer import analyze_interview_video
            from utils.audio_analyzer import analyze_interview_audio
            from utils.answer_analyzer import analyze_interview_answer
            ai_analysis_available = True
            logger.info('✅ AI analysis modules loaded successfully')
            print(f'✅ AI ANALYSIS AVAILABLE: All modules imported successfully')
        except Exception as e:
            logger.warning(f'❌ AI analysis modules unavailable: {e}')
            logger.info('Using lightweight analysis fallback')
            print(f'❌ AI ANALYSIS FAILED: {e}')
            print(f'📋 Import error details: {type(e).__name__}: {str(e)}')
            print(f'🔄 SWITCHING TO LIGHTWEIGHT ANALYSIS')
            try:
                from utils.lightweight_video_analyzer import analyze_interview_video_lightweight
                from utils.lightweight_audio_analyzer import analyze_interview_audio_lightweight
                from utils.lightweight_answer_analyzer import analyze_interview_answer_lightweight
                # Alias the lightweight functions to the expected names
                analyze_interview_video = analyze_interview_video_lightweight
                analyze_interview_audio = analyze_interview_audio_lightweight
                analyze_interview_answer = analyze_interview_answer_lightweight
                ai_analysis_available = True  # Lightweight analysis is available
                logger.info('✅ Lightweight analysis modules loaded successfully')
                print(f'✅ LIGHTWEIGHT ANALYSIS AVAILABLE: Using basic analysis modules')
            except Exception as e2:
                logger.error(f'❌ Lightweight analysis also failed: {e2}')
                print(f'❌ LIGHTWEIGHT ANALYSIS FAILED: {e2}')
                from utils.simple_scoring import generate_simple_interview_analysis
                ai_analysis_available = False
        
        # If AI analysis is not available, skip detailed processing and use simplified scoring
        if not ai_analysis_available:
            logger.info('Skipping detailed video analysis - using simplified scoring only')
            responses_analysis = [{
                'question_index': i,
                'question_text': request.form.get(f'response_{i}_question', f'Question {i+1}'),
                'duration_seconds': int(request.form.get(f'response_{i}_duration', 120000)) / 1000,
                'note': 'Simplified scoring - AI analysis unavailable'
            } for i in range(total_questions)]
        else:
            # Process each response with AI analysis
            for i in range(total_questions):
                question_key = f'response_{i}_question'
                video_key = f'response_{i}_video'
                duration_key = f'response_{i}_duration'
                
                question_text = request.form.get(question_key, f'Question {i+1}')
                video_file = request.files.get(video_key)
                duration = int(request.form.get(duration_key, 0))
                
                if video_file:
                    # Save file temporarily for analysis
                    with tempfile.NamedTemporaryFile(suffix='.webm', delete=False) as temp_file:
                        video_file.save(temp_file.name)
                        temp_video_path = temp_file.name

                    try:
                        # Analyze video (includes audio extraction)
                        logger.info(f'Analyzing response {i+1}: {question_text}')

                        # Perform AI analysis
                        video_analysis = analyze_interview_video(temp_video_path)
                        audio_analysis = analyze_interview_audio(temp_video_path)

                        # Get session info for answer analysis
                        interview_manager = get_interview_manager()
                        session_obj = interview_manager.active_sessions.get(session_id)

                        # Analyze answer content if we have the expected answer
                        answer_analysis = {}
                        if session_obj and i < len(session_obj.questions):
                            question_data = session_obj.questions[i]
                            expected_answer = question_data.get('expected_answer', '')
                            role = session_obj.role
                            # Get transcribed text from audio analysis
                            transcribed_text = ''
                            if 'speech_quality' in audio_analysis and 'transcription' in audio_analysis['speech_quality']:
                                transcribed_text = audio_analysis['speech_quality']['transcription']

                            if transcribed_text and expected_answer:
                                logger.info(f'Analyzing answer content for question {i+1}')
                                try:
                                    answer_analysis = analyze_interview_answer(
                                        transcribed_text,
                                        expected_answer,
                                        question_text,
                                        role
                                    )
                                    logger.info(f'Answer analysis completed for question {i+1}')
                                except Exception as e:
                                    logger.error(f'Answer analysis failed for question {i+1}: {e}')
                                    answer_analysis = {'error': f'Answer analysis failed: {str(e)}'}
                            else:
                                answer_analysis = {'note': 'No transcription or expected answer available'}

                        response_analysis = {
                            'question_index': i,
                            'question_text': question_text,
                            'duration_seconds': duration / 1000,  # Convert ms to seconds
                            'video_analysis': video_analysis,
                            'audio_analysis': audio_analysis,
                            'answer_analysis': answer_analysis
                        }

                        responses_analysis.append(response_analysis)
                        logger.info(f'Successfully analyzed response {i+1}')

                    except Exception as e:
                        logger.error(f'Error analyzing response {i+1}: {e}')
                        # Add error entry
                        responses_analysis.append({
                            'question_index': i,
                            'question_text': question_text,
                            'error': str(e),
                            'duration_seconds': duration / 1000
                        })

                    finally:
                        # Clean up temp file
                        try:
                            os.unlink(temp_video_path)
                        except:
                            pass
                else:
                    # No video file for this response (question was skipped)
                    logger.info(f'No video file for response {i+1}: {question_text} - question was skipped')
                    responses_analysis.append({
                        'question_index': i,
                        'question_text': question_text,
                        'duration_seconds': duration / 1000,
                        'note': 'Question was not answered (skipped)',
                        'skipped': True
                    })
        
        # Calculate total interview duration from all responses
        print(f"\n=== BACKEND DURATION CALCULATION ===")
        total_duration_seconds = 0
        for i in range(total_questions):
            duration_ms = int(request.form.get(f'response_{i}_duration', 120000))  # Default 2 minutes
            duration_sec = duration_ms / 1000
            total_duration_seconds += duration_sec
            print(f"Question {i+1}: {duration_ms}ms ({duration_sec:.1f}s)")

        print(f"TOTAL DURATION: {total_duration_seconds} seconds ({total_duration_seconds/60:.1f} minutes)")
        print(f"AVERAGE PER QUESTION: {total_duration_seconds/total_questions:.1f} seconds")
        logger.info(f'Total interview duration: {total_duration_seconds} seconds ({total_duration_seconds/60:.1f} minutes)')

        # Determine which analysis to use based on what's available
        valid_responses = [r for r in responses_analysis if 'error' not in r and not r.get('skipped', False)]

        if ai_analysis_available and len(valid_responses) > 0:
            # Use AI/lightweight analysis results
            logger.info('Using AI/lightweight analysis results')
            final_report = calculate_overall_performance(responses_analysis)
        else:
            # Use simplified scoring fallback
            logger.info('Using simplified scoring due to AI analysis unavailability or failures')
            from utils.simple_scoring import generate_simple_interview_analysis
            final_report = generate_simple_interview_analysis(session_id, total_questions, len(responses_analysis), int(total_duration_seconds))
        
        # Store results in database
        try:
            from datetime import datetime
            execute_query(
                'UPDATE interview_sessions SET completed_at = ? WHERE session_id = ?',
                (datetime.now(), session_id)
            )
        except Exception as e:
            logger.warning(f'Failed to update session completion: {e}')

        # Automatically save performance data to the performance system
        try:
            from app.performance import save_interview_performance
            performance_saved = save_interview_performance(
                session_id=session_id,
                final_report=final_report,
                total_questions=total_questions,
                total_duration_seconds=int(total_duration_seconds) if 'total_duration_seconds' in locals() else None
            )
            logger.info(f'Performance data saved: {performance_saved}')
        except Exception as e:
            logger.warning(f'Failed to save performance data: {e}')

        return jsonify({
            'success': True,
            'final_report': final_report,
            'responses_analyzed': len(responses_analysis),
            'session_id': session_id
        })
        
    except Exception as e:
        logger.error(f"Error analyzing complete interview: {e}")
        return jsonify({'error': 'Failed to analyze interview', 'details': str(e)}), 500

def calculate_overall_performance(responses_analysis):
    """
    Calculate overall performance metrics from all responses
    """
    valid_responses = [r for r in responses_analysis if 'error' not in r]
    
    if not valid_responses:
        return {
            'overall_performance': {
                'overall_score': 0,
                'overall_rating': 'incomplete',
                'strengths': ['Interview completed'],
                'improvement_areas': ['Technical analysis could not be performed']
            },
            'session_info': {
                'questions_answered': len(responses_analysis),
                'analysis_successful': 0
            }
        }
    
    # Aggregate scores from all responses
    total_confidence = 0
    total_speech_quality = 0
    total_nervousness = 0
    total_answer_accuracy = 0
    total_technical_accuracy = 0
    total_completeness = 0
    total_grammar_score = 0
    languages_detected = set()
    answer_analyses_count = 0
    
    for response in valid_responses:
        video_analysis = response.get('video_analysis', {})
        audio_analysis = response.get('audio_analysis', {})
        answer_analysis = response.get('answer_analysis', {})
        
        # Video metrics
        if 'overall_metrics' in video_analysis:
            total_confidence += video_analysis['overall_metrics'].get('confidence_score', 0)
        elif 'confidence_score' in video_analysis:
            total_confidence += video_analysis['confidence_score']
        
        # Audio metrics  
        speech_quality = audio_analysis.get('speech_quality', {})
        if 'avg_log_probability' in speech_quality:
            # Convert log probability to percentage (higher is better)
            quality_score = min(100, max(0, (speech_quality['avg_log_probability'] + 1) * 50))
            total_speech_quality += quality_score
        
        # Handle different audio analysis structures
        if 'audio_features' in audio_analysis:
            audio_features = audio_analysis['audio_features']
            if 'nervousness_score' in audio_features:
                total_nervousness += audio_features['nervousness_score']
        elif 'voice_features' in audio_analysis:
            voice_features = audio_analysis['voice_features']
            if 'nervousness_score' in voice_features:
                total_nervousness += voice_features['nervousness_score']
        
        # Answer analysis metrics (NEW)
        if answer_analysis and 'error' not in answer_analysis:
            answer_analyses_count += 1
            
            # Overall answer scores
            if 'overall_scores' in answer_analysis:
                overall_scores = answer_analysis['overall_scores']
                total_answer_accuracy += overall_scores.get('total_score', 0)
            
            # Technical accuracy
            if 'technical_accuracy' in answer_analysis:
                tech_acc = answer_analysis['technical_accuracy']
                total_technical_accuracy += tech_acc.get('accuracy_percentage', 0)
            
            # Completeness
            if 'completeness' in answer_analysis:
                completeness = answer_analysis['completeness']
                total_completeness += completeness.get('overall_completeness', 0)
            
            # Grammar quality
            if 'grammar_quality' in answer_analysis:
                grammar = answer_analysis['grammar_quality']
                total_grammar_score += grammar.get('grammar_score', 0)
        
        # Language detection
        if 'language' in speech_quality:
            languages_detected.add(speech_quality['language'])
    
    # Calculate averages
    num_responses = len(valid_responses)
    avg_confidence = total_confidence / num_responses if num_responses > 0 else 0
    avg_speech_quality = total_speech_quality / num_responses if num_responses > 0 else 0  
    avg_nervousness = total_nervousness / num_responses if num_responses > 0 else 0
    
    # Calculate answer analysis averages (NEW)
    avg_answer_accuracy = total_answer_accuracy / answer_analyses_count if answer_analyses_count > 0 else 0
    avg_technical_accuracy = total_technical_accuracy / answer_analyses_count if answer_analyses_count > 0 else 0
    avg_completeness = total_completeness / answer_analyses_count if answer_analyses_count > 0 else 0
    avg_grammar_score = total_grammar_score / answer_analyses_count if answer_analyses_count > 0 else 0
    
    # Check for non-English responses
    non_english_detected = bool(languages_detected - {'english', 'en'})
    
    # Enhanced overall score calculation including answer analysis
    technical_score = avg_speech_quality
    behavioral_score = avg_confidence  
    communication_score = max(0, avg_speech_quality - (avg_nervousness * 0.5))
    
    # NEW: Content accuracy score (from answer analysis)
    content_accuracy_score = (avg_answer_accuracy + avg_technical_accuracy + avg_completeness) / 3 if answer_analyses_count > 0 else 50
    
    # Apply language penalty if non-English detected
    if non_english_detected:
        language_penalty = 70  # Significant penalty for non-English
        technical_score = max(0, technical_score - language_penalty)
        communication_score = max(0, communication_score - language_penalty)
    
    # Updated overall score with answer analysis (40% weight on content accuracy!)
    if answer_analyses_count > 0:
        overall_score = (
            content_accuracy_score * 0.40 +  # Answer accuracy is most important
            behavioral_score * 0.25 +        # Confidence and composure  
            technical_score * 0.20 +         # Speech quality
            communication_score * 0.15       # Communication effectiveness
        )
    else:
        # Fallback to original scoring if no answer analysis
        overall_score = (technical_score * 0.4) + (behavioral_score * 0.3) + (communication_score * 0.3)
    
    # Determine rating
    if overall_score >= 90:
        rating = 'excellent'
    elif overall_score >= 80:
        rating = 'good'
    elif overall_score >= 70:
        rating = 'average'
    elif overall_score >= 60:
        rating = 'below average'
    else:
        rating = 'needs improvement'
    
    # Generate insights including answer analysis
    strengths = []
    improvement_areas = []
    
    # Behavioral analysis
    if avg_confidence >= 75:
        strengths.append('Confident presentation and body language')
    elif avg_confidence < 50:
        improvement_areas.append('Work on building confidence and reducing anxiety')
    
    if avg_nervousness < 30:
        strengths.append('Calm and composed demeanor')
    elif avg_nervousness > 60:
        improvement_areas.append('Practice relaxation techniques to reduce nervousness')
    
    # Answer content analysis (NEW)
    if answer_analyses_count > 0:
        if avg_answer_accuracy >= 80:
            strengths.append('Strong technical knowledge and accurate answers')
        elif avg_answer_accuracy < 60:
            improvement_areas.append('Review fundamental concepts and practice technical questions')
        
        if avg_technical_accuracy >= 75:
            strengths.append('Good use of technical terminology and concepts')
        elif avg_technical_accuracy < 50:
            improvement_areas.append('Improve technical vocabulary and concept understanding')
        
        if avg_completeness >= 80:
            strengths.append('Comprehensive and detailed responses')
        elif avg_completeness < 60:
            improvement_areas.append('Provide more complete and detailed answers')
        
        if avg_grammar_score >= 85:
            strengths.append('Excellent grammar and communication clarity')
        elif avg_grammar_score < 70:
            improvement_areas.append('Focus on grammar and sentence structure')
    
    # Communication analysis  
    if non_english_detected:
        improvement_areas.append('Focus on English communication for better assessment')
        improvement_areas.append('Practice technical vocabulary in English')
    
    if avg_speech_quality >= 70:
        strengths.append('Good speech clarity and articulation')
    elif avg_speech_quality < 50:
        improvement_areas.append('Improve speech clarity and pacing')
    
    # Ensure we have some feedback
    if not strengths:
        strengths.append('Completed the interview process')
    if not improvement_areas:
        improvement_areas.append('Continue practicing interview skills')
    
    final_result = {
        'overall_performance': {
            'overall_score': round(overall_score, 1),
            'overall_rating': rating,
            'strengths': strengths,
            'improvement_areas': improvement_areas,
            'technical_score': round(technical_score, 1),
            'behavioral_score': round(behavioral_score, 1),
            'communication_score': round(communication_score, 1),
            'content_accuracy_score': round(content_accuracy_score, 1),  # NEW
            'language_analysis': {
                'languages_detected': list(languages_detected),
                'non_english_detected': non_english_detected
            }
        },
        'answer_analysis_summary': {  # NEW section
            'answers_analyzed': answer_analyses_count,
            'avg_answer_accuracy': round(avg_answer_accuracy, 1),
            'avg_technical_accuracy': round(avg_technical_accuracy, 1),
            'avg_completeness': round(avg_completeness, 1),
            'avg_grammar_score': round(avg_grammar_score, 1),
            'analysis_enabled': answer_analyses_count > 0
        },
        'session_info': {
            'questions_answered': len(responses_analysis),
            'analysis_successful': len(valid_responses),
            'detailed_responses': responses_analysis  # Include full analysis data
        }
    }

    # DEBUG: Print final calculated scores
    print("\n" + "🏁"*30)
    print("FINAL INTERVIEW REPORT CALCULATION")
    print("🏁"*30)
    print(f"📊 FINAL SCORES:")
    print(f"  Overall Score: {round(overall_score, 1)}% ({rating})")
    print(f"  Technical Score: {round(technical_score, 1)}%")
    print(f"  Behavioral Score: {round(behavioral_score, 1)}%")
    print(f"  Communication Score: {round(communication_score, 1)}%")
    print(f"  Content Accuracy: {round(content_accuracy_score, 1)}%")
    print(f"\n📈 RAW CALCULATIONS:")
    print(f"  Avg Confidence: {avg_confidence:.1f}%")
    print(f"  Avg Speech Quality: {avg_speech_quality:.1f}%")
    print(f"  Avg Nervousness: {avg_nervousness:.1f}%")
    print(f"  Questions Analyzed: {len(valid_responses)}/{len(responses_analysis)}")
    print(f"\n💡 FEEDBACK:")
    print(f"  Strengths: {len(strengths)} items")
    print(f"  Improvements: {len(improvement_areas)} items")
    print("🏁"*30 + "\n")

    return final_result

@live_interview_bp.route('/end-session', methods=['POST'])
def end_interview_session():
    """
    End interview session and generate final report
    """
    try:
        if 'user_id' not in session:
            return jsonify({'error': 'Not authenticated'}), 401
        
        data = request.get_json()
        session_id = data.get('session_id', '')
        
        if not session_id:
            return jsonify({'error': 'Session ID is required'}), 400
        
        interview_manager = get_interview_manager()
        
        # Verify session belongs to user
        status = interview_manager.get_session_status(session_id)
        if not status or status['user_id'] != session['user_id']:
            return jsonify({'error': 'Unauthorized access to session'}), 403
        
        # End session and get final report
        final_report = interview_manager.end_interview_session(session_id)
        
        # Update database
        execute_query(
            "UPDATE interview_sessions SET completed_at = ? WHERE session_id = ?",
            (datetime.now(), session_id)
        )
        
        return jsonify({
            'success': True,
            'final_report': final_report,
            'message': 'Interview session completed successfully'
        }), 200
        
    except Exception as e:
        logger.error(f"Error ending interview session: {e}")
        return jsonify({'error': 'Failed to end interview session', 'details': str(e)}), 500

@live_interview_bp.route('/available-roles', methods=['GET'])
def get_available_roles():
    """
    Get all available roles for interviews
    """
    try:
        # Bypass authentication for testing
        logger.info('Getting available roles')
        
        # Get roles with question counts
        roles = execute_query(
            """SELECT r.id, r.role_name, r.description, 
                      COUNT(q.id) as question_count,
                      COUNT(CASE WHEN q.difficulty = 'easy' THEN 1 END) as easy_count,
                      COUNT(CASE WHEN q.difficulty = 'intermediate' THEN 1 END) as intermediate_count,
                      COUNT(CASE WHEN q.difficulty = 'advanced' THEN 1 END) as advanced_count
               FROM roles r 
               LEFT JOIN questions q ON r.id = q.role_id 
               GROUP BY r.id, r.role_name, r.description
               HAVING question_count > 0
               ORDER BY r.role_name""",
            fetch=True
        )
        
        return jsonify({
            'success': True,
            'roles': roles
        }), 200
        
    except Exception as e:
        logger.error(f"Error getting available roles: {e}")
        return jsonify({'error': 'Failed to get available roles', 'details': str(e)}), 500

@live_interview_bp.route('/user-sessions', methods=['GET'])
def get_user_interview_sessions():
    """
    Get all interview sessions for current user
    """
    try:
        if 'user_id' not in session:
            return jsonify({'error': 'Not authenticated'}), 401
        
        # Get user's interview sessions
        sessions = execute_query(
            """SELECT is.id, is.session_id, r.role_name,
                      is.started_at, is.completed_at,
                      CASE WHEN is.completed_at IS NOT NULL THEN 'completed' ELSE 'active' END as status
               FROM interview_sessions is
               JOIN roles r ON is.role_id = r.id
               WHERE is.user_id = ?
               ORDER BY is.started_at DESC""",
            (session['user_id'],),
            fetch=True
        )
        
        return jsonify({
            'success': True,
            'sessions': sessions
        }), 200
        
    except Exception as e:
        logger.error(f"Error getting user sessions: {e}")
        return jsonify({'error': 'Failed to get user sessions', 'details': str(e)}), 500

@live_interview_bp.route('/check-silence', methods=['POST'])
def check_silence_warning():
    """
    Check if user has been silent for more than 1 minute during interview
    """
    try:
        if 'user_id' not in session:
            return jsonify({'error': 'Not authenticated'}), 401

        data = request.get_json()
        session_id = data.get('session_id', '')
        silence_duration_seconds = data.get('silence_duration', 0)

        if not session_id:
            return jsonify({'error': 'Session ID is required'}), 400

        interview_manager = get_interview_manager()

        # Verify session belongs to user
        status = interview_manager.get_session_status(session_id)
        if not status or status['user_id'] != session['user_id']:
            return jsonify({'error': 'Unauthorized access to session'}), 403

        # Check if silence exceeds 1 minute (60 seconds)
        silence_threshold = 60  # seconds
        should_warn = silence_duration_seconds >= silence_threshold

        warning_message = None
        if should_warn:
            if silence_duration_seconds >= 120:  # 2 minutes
                warning_message = "You've been silent for over 2 minutes. Please continue with your answer or move to the next question."
            else:
                warning_message = "You've been silent for over 1 minute. Please continue speaking to complete your response."

        return jsonify({
            'success': True,
            'should_warn': should_warn,
            'silence_duration': silence_duration_seconds,
            'warning_message': warning_message,
            'threshold_seconds': silence_threshold
        }), 200

    except Exception as e:
        logger.error(f"Error checking silence: {e}")
        return jsonify({'error': 'Failed to check silence', 'details': str(e)}), 500

@live_interview_bp.route('/test-camera', methods=['GET'])
def test_camera_access():
    """
    Test camera access for interview preparation
    """
    try:
        if 'user_id' not in session:
            return jsonify({'error': 'Not authenticated'}), 401
        
        import cv2
        
        # Try to open camera
        cap = cv2.VideoCapture(0)
        
        if cap.isOpened():
            # Get camera properties
            width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
            height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
            fps = cap.get(cv2.CAP_PROP_FPS)
            
            cap.release()
            
            return jsonify({
                'success': True,
                'camera_available': True,
                'camera_info': {
                    'resolution': f"{width}x{height}",
                    'fps': fps
                },
                'message': 'Camera is ready for interview'
            }), 200
        else:
            return jsonify({
                'success': False,
                'camera_available': False,
                'message': 'Camera not accessible'
            }), 200
        
    except Exception as e:
        logger.error(f"Error testing camera: {e}")
        return jsonify({
            'success': False,
            'camera_available': False,
            'error': str(e)
        }), 200