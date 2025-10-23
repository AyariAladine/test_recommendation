"""
AI Task Recommender - Flask API
Main application entry point
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
from models.task_recommender import TaskRecommender
from models.user_profile import UserProfile
import os
from datetime import datetime

app = Flask(__name__)

# Enable CORS for Next.js frontend
CORS(app, resources={
    r"/api/*": {
        "origins": ["http://localhost:3000", "http://localhost:3001", "http://192.168.56.1:3000", "http://192.168.56.1:3001"],
        "methods": ["GET", "POST", "PUT", "DELETE"],
        "allow_headers": ["Content-Type", "Authorization"]
    }
})

# Initialize recommender
recommender = TaskRecommender()

@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'ok',
        'service': 'AI Task Recommender',
        'timestamp': datetime.now().isoformat()
    })

@app.route('/api/recommend', methods=['POST'])
def recommend_tasks():
    """
    Get personalized task recommendations
    
    Expected JSON body:
    {
        "userId": "string",
        "experience": "new|intermediate|expert",
        "skillLevel": 1-10,
        "age": number,
        "timeSpentCoding": number (hours/week),
        "motivation": "high|medium|low",
        "activityLevel": "active|inactive",
        "completionRate": 0-1 (optional),
        "engagementScore": 0-100 (optional)
    }
    """
    try:
        data = request.get_json()
        
        # Validate required fields
        required_fields = ['userId', 'experience', 'skillLevel', 'motivation', 'activityLevel']
        for field in required_fields:
            if field not in data:
                return jsonify({'error': f'Missing required field: {field}'}), 400
        
        # Create user profile
        user_profile = UserProfile(
            user_id=data['userId'],
            experience=data['experience'],
            skill_level=data['skillLevel'],
            age=data.get('age', 25),
            time_spent_coding=data.get('timeSpentCoding', 5),
            motivation=data['motivation'],
            activity_level=data['activityLevel'],
            completion_rate=data.get('completionRate', 0.7),
            engagement_score=data.get('engagementScore', 50)
        )
        
        # Get recommendations
        recommendations = recommender.recommend(user_profile)
        
        return jsonify(recommendations), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/update-behavior', methods=['POST'])
def update_behavior():
    """
    Update user behavior data for adaptive learning
    
    Expected JSON body:
    {
        "userId": "string",
        "taskCompleted": boolean,
        "timeSpent": number (minutes),
        "difficulty": "easy|medium|hard",
        "taskId": "string"
    }
    """
    try:
        data = request.get_json()
        
        required_fields = ['userId', 'taskCompleted', 'difficulty']
        for field in required_fields:
            if field not in data:
                return jsonify({'error': f'Missing required field: {field}'}), 400
        
        # Update behavior tracking
        result = recommender.update_user_behavior(
            user_id=data['userId'],
            task_completed=data['taskCompleted'],
            time_spent=data.get('timeSpent', 0),
            difficulty=data['difficulty'],
            task_id=data.get('taskId', '')
        )
        
        return jsonify(result), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/user-stats/<user_id>', methods=['GET'])
def get_user_stats(user_id):
    """Get user learning statistics"""
    try:
        stats = recommender.get_user_statistics(user_id)
        return jsonify(stats), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/tasks/database', methods=['GET'])
def get_task_database():
    """Get all available tasks (for testing)"""
    try:
        tasks = recommender.get_all_tasks()
        return jsonify({'tasks': tasks}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    debug = os.environ.get('FLASK_ENV') == 'development'
    
    print(f"""
    🤖 AI Task Recommender Service Started
    =====================================
    Port: {port}
    Debug: {debug}
    CORS Enabled for: localhost:3000, localhost:3001
    
    API Endpoints:
    - GET  /health
    - POST /api/recommend
    - POST /api/update-behavior
    - GET  /api/user-stats/<user_id>
    - GET  /api/tasks/database
    
    Ready to recommend tasks! 🚀
    """)
    
    app.run(host='0.0.0.0', port=port, debug=debug)
