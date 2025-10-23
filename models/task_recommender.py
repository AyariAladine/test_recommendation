"""
AI Task Recommender Engine
Intelligent task assignment based on user profile and behavior
"""

import json
import os
from datetime import datetime
import numpy as np
from sklearn.tree import DecisionTreeClassifier
from collections import defaultdict

class TaskRecommender:
    def __init__(self):
        self.task_database = self._load_task_database()
        self.user_behavior = self._load_user_behavior()
        self.model = self._initialize_model()
        
    def _load_task_database(self):
        """Load task database or create default"""
        return {
            'easy': [
                {
                    'id': 'easy_1',
                    'title': 'Hello World',
                    'description': 'Create a program that prints "Hello, World!"',
                    'difficulty': 'easy',
                    'category': 'basics',
                    'estimatedTime': 15,
                    'skills': ['syntax', 'output']
                },
                {
                    'id': 'easy_2',
                    'title': 'Variable Declaration',
                    'description': 'Create variables of different types and print them',
                    'difficulty': 'easy',
                    'category': 'basics',
                    'estimatedTime': 20,
                    'skills': ['variables', 'data_types']
                },
                {
                    'id': 'easy_3',
                    'title': 'Simple Calculator',
                    'description': 'Create a program that adds two numbers',
                    'difficulty': 'easy',
                    'category': 'basics',
                    'estimatedTime': 25,
                    'skills': ['arithmetic', 'input']
                },
                {
                    'id': 'easy_4',
                    'title': 'String Manipulation',
                    'description': 'Reverse a string input by the user',
                    'difficulty': 'easy',
                    'category': 'strings',
                    'estimatedTime': 30,
                    'skills': ['strings', 'loops']
                },
                {
                    'id': 'easy_5',
                    'title': 'Even or Odd',
                    'description': 'Check if a number is even or odd',
                    'difficulty': 'easy',
                    'category': 'conditionals',
                    'estimatedTime': 20,
                    'skills': ['conditionals', 'modulo']
                }
            ],
            'medium': [
                {
                    'id': 'medium_1',
                    'title': 'Fibonacci Sequence',
                    'description': 'Generate the first N numbers of the Fibonacci sequence',
                    'difficulty': 'medium',
                    'category': 'algorithms',
                    'estimatedTime': 45,
                    'skills': ['loops', 'sequences', 'algorithms']
                },
                {
                    'id': 'medium_2',
                    'title': 'Prime Number Checker',
                    'description': 'Determine if a number is prime',
                    'difficulty': 'medium',
                    'category': 'algorithms',
                    'estimatedTime': 40,
                    'skills': ['loops', 'mathematics', 'optimization']
                },
                {
                    'id': 'medium_3',
                    'title': 'Todo List Manager',
                    'description': 'Create a simple todo list with add, remove, and list functions',
                    'difficulty': 'medium',
                    'category': 'data_structures',
                    'estimatedTime': 60,
                    'skills': ['arrays', 'functions', 'crud']
                },
                {
                    'id': 'medium_4',
                    'title': 'Word Counter',
                    'description': 'Count the frequency of words in a text',
                    'difficulty': 'medium',
                    'category': 'strings',
                    'estimatedTime': 50,
                    'skills': ['strings', 'dictionaries', 'parsing']
                },
                {
                    'id': 'medium_5',
                    'title': 'Temperature Converter',
                    'description': 'Convert between Celsius, Fahrenheit, and Kelvin',
                    'difficulty': 'medium',
                    'category': 'functions',
                    'estimatedTime': 35,
                    'skills': ['functions', 'mathematics', 'validation']
                }
            ],
            'hard': [
                {
                    'id': 'hard_1',
                    'title': 'Binary Search Tree',
                    'description': 'Implement a binary search tree with insert, search, and delete operations',
                    'difficulty': 'hard',
                    'category': 'data_structures',
                    'estimatedTime': 120,
                    'skills': ['trees', 'recursion', 'algorithms']
                },
                {
                    'id': 'hard_2',
                    'title': 'Sorting Algorithm Comparison',
                    'description': 'Implement quicksort, mergesort, and compare performance',
                    'difficulty': 'hard',
                    'category': 'algorithms',
                    'estimatedTime': 90,
                    'skills': ['sorting', 'complexity', 'analysis']
                },
                {
                    'id': 'hard_3',
                    'title': 'Web Scraper',
                    'description': 'Build a web scraper that extracts data from a website',
                    'difficulty': 'hard',
                    'category': 'web',
                    'estimatedTime': 100,
                    'skills': ['http', 'parsing', 'async']
                },
                {
                    'id': 'hard_4',
                    'title': 'Mini Database',
                    'description': 'Create a simple in-memory database with CRUD operations',
                    'difficulty': 'hard',
                    'category': 'databases',
                    'estimatedTime': 110,
                    'skills': ['data_structures', 'persistence', 'indexing']
                },
                {
                    'id': 'hard_5',
                    'title': 'API Rate Limiter',
                    'description': 'Implement a token bucket rate limiting algorithm',
                    'difficulty': 'hard',
                    'category': 'systems',
                    'estimatedTime': 80,
                    'skills': ['algorithms', 'concurrency', 'systems']
                }
            ]
        }
    
    def _load_user_behavior(self):
        """Load user behavior data"""
        return defaultdict(lambda: {
            'completionHistory': [],
            'lastTaskDifficulty': 'medium',
            'totalTasksCompleted': 0,
            'totalTasksAssigned': 0,
            'averageCompletionTime': 0,
            'lastActivity': None
        })
    
    def _initialize_model(self):
        """Initialize simple ML model for difficulty prediction"""
        # Simple decision tree for demonstration
        # In production, this would be trained on real data
        model = DecisionTreeClassifier(max_depth=5, random_state=42)
        
        # Dummy training data (in production, use real user data)
        X_train = np.array([
            [1, 2, 20, 2, 1, 0, 40, 30],  # new, low motivation
            [1, 4, 22, 5, 2, 1, 60, 50],  # new, medium motivation
            [2, 6, 25, 10, 3, 1, 75, 70],  # intermediate, high motivation
            [3, 8, 30, 15, 3, 1, 85, 85],  # expert, high motivation
            [2, 5, 28, 8, 2, 1, 65, 60],  # intermediate, medium motivation
        ])
        y_train = np.array([0, 0, 1, 2, 1])  # 0=easy, 1=medium, 2=hard
        
        model.fit(X_train, y_train)
        return model
    
    def recommend(self, user_profile):
        """
        Main recommendation function
        Returns task recommendations based on user profile
        """
        # Determine difficulty level
        difficulty = self._determine_difficulty(user_profile)
        
        # Determine number of tasks per week
        tasks_per_week = self._calculate_tasks_per_week(user_profile)
        
        # Get tasks from database
        available_tasks = self.task_database.get(difficulty, [])
        
        # Select tasks (with diversity)
        selected_tasks = self._select_diverse_tasks(
            available_tasks, 
            min(tasks_per_week, len(available_tasks))
        )
        
        # Generate adaptive message
        adaptive_message = self._generate_adaptive_message(user_profile, difficulty, tasks_per_week)
        
        return {
            'tasks': selected_tasks,
            'tasksPerWeek': tasks_per_week,
            'difficulty': difficulty,
            'adaptiveMessage': adaptive_message,
            'userProfile': user_profile.to_dict(),
            'recommendationTimestamp': datetime.now().isoformat()
        }
    
    def _determine_difficulty(self, user_profile):
        """Determine appropriate task difficulty"""
        # Rule-based + ML hybrid approach
        
        # Check user behavior history
        behavior = self.user_behavior[user_profile.user_id]
        completion_history = behavior['completionHistory'][-10:]  # Last 10 tasks
        
        if len(completion_history) >= 5:
            recent_completion_rate = sum(completion_history) / len(completion_history)
            
            # Adaptive difficulty adjustment
            if recent_completion_rate < 0.5:
                # User struggling, decrease difficulty
                if user_profile.experience == 'intermediate':
                    return 'easy'
                elif user_profile.experience == 'expert':
                    return 'medium'
            elif recent_completion_rate > 0.9:
                # User excelling, increase difficulty
                if user_profile.experience == 'new':
                    return 'medium'
                elif user_profile.experience == 'intermediate':
                    return 'hard'
        
        # Default mapping based on experience
        difficulty_map = {
            'new': 'easy',
            'intermediate': 'medium',
            'expert': 'hard'
        }
        
        base_difficulty = difficulty_map.get(user_profile.experience, 'medium')
        
        # Adjust based on skill level
        if user_profile.skill_level <= 3:
            return 'easy'
        elif user_profile.skill_level <= 7:
            return 'medium' if base_difficulty != 'easy' else 'easy'
        else:
            return 'hard' if base_difficulty == 'hard' else 'medium'
    
    def _calculate_tasks_per_week(self, user_profile):
        """Calculate optimal number of tasks per week"""
        base_tasks = 0
        
        # Motivation-based assignment
        if user_profile.motivation == 'high':
            base_tasks = 5
        elif user_profile.motivation == 'medium':
            base_tasks = 3
        else:  # low motivation
            base_tasks = 1
        
        # Adjust for activity level
        if user_profile.activity_level == 'inactive':
            base_tasks = max(1, base_tasks - 2)
        
        # Adjust for time availability
        if user_profile.time_spent_coding < 3:
            base_tasks = min(base_tasks, 2)
        elif user_profile.time_spent_coding > 10:
            base_tasks = min(base_tasks + 1, 6)
        
        # Adjust based on completion rate
        if user_profile.completion_rate < 0.5:
            base_tasks = max(1, base_tasks - 1)
        
        return base_tasks
    
    def _select_diverse_tasks(self, tasks, count):
        """Select diverse tasks from different categories"""
        if not tasks or count == 0:
            return []
        
        # Group by category
        by_category = defaultdict(list)
        for task in tasks:
            by_category[task['category']].append(task)
        
        selected = []
        categories = list(by_category.keys())
        category_index = 0
        
        while len(selected) < count and len(selected) < len(tasks):
            category = categories[category_index % len(categories)]
            if by_category[category]:
                task = by_category[category].pop(0)
                selected.append(task)
            category_index += 1
        
        return selected
    
    def _generate_adaptive_message(self, user_profile, difficulty, tasks_count):
        """Generate personalized motivational message"""
        messages = []
        
        if user_profile.motivation == 'high':
            messages.append("Great enthusiasm! ")
        elif user_profile.motivation == 'low':
            messages.append("Let's start small and build momentum. ")
        
        if difficulty == 'easy':
            messages.append(f"I've selected {tasks_count} beginner-friendly tasks to build your foundation. ")
        elif difficulty == 'medium':
            messages.append(f"You're ready for {tasks_count} intermediate challenges! ")
        else:
            messages.append(f"Time to push your limits with {tasks_count} advanced tasks! ")
        
        behavior = self.user_behavior[user_profile.user_id]
        if behavior['totalTasksCompleted'] > 10:
            completion_rate = behavior['totalTasksCompleted'] / max(behavior['totalTasksAssigned'], 1)
            if completion_rate > 0.8:
                messages.append("You're making excellent progress! Keep it up! 🚀")
            elif completion_rate > 0.5:
                messages.append("Good work! Stay consistent! 💪")
        
        return ''.join(messages)
    
    def update_user_behavior(self, user_id, task_completed, time_spent, difficulty, task_id):
        """Update user behavior for adaptive learning"""
        behavior = self.user_behavior[user_id]
        
        # Update completion history
        behavior['completionHistory'].append(1 if task_completed else 0)
        
        # Keep only last 20 records
        if len(behavior['completionHistory']) > 20:
            behavior['completionHistory'] = behavior['completionHistory'][-20:]
        
        # Update statistics
        if task_completed:
            behavior['totalTasksCompleted'] += 1
        behavior['totalTasksAssigned'] += 1
        behavior['lastTaskDifficulty'] = difficulty
        behavior['lastActivity'] = datetime.now().isoformat()
        
        # Update average completion time
        if time_spent > 0:
            total_time = behavior.get('totalTimeSpent', 0)
            total_completed = behavior['totalTasksCompleted']
            behavior['totalTimeSpent'] = total_time + time_spent
            behavior['averageCompletionTime'] = behavior['totalTimeSpent'] / max(total_completed, 1)
        
        return {
            'success': True,
            'userId': user_id,
            'updatedBehavior': behavior,
            'message': 'Behavior updated successfully'
        }
    
    def get_user_statistics(self, user_id):
        """Get user learning statistics"""
        behavior = self.user_behavior.get(user_id)
        
        if not behavior:
            return {
                'userId': user_id,
                'message': 'No data available for this user'
            }
        
        completion_rate = 0
        if behavior['totalTasksAssigned'] > 0:
            completion_rate = behavior['totalTasksCompleted'] / behavior['totalTasksAssigned']
        
        recent_performance = 0
        if len(behavior['completionHistory']) > 0:
            recent_performance = sum(behavior['completionHistory'][-5:]) / min(len(behavior['completionHistory']), 5)
        
        return {
            'userId': user_id,
            'totalTasksCompleted': behavior['totalTasksCompleted'],
            'totalTasksAssigned': behavior['totalTasksAssigned'],
            'overallCompletionRate': round(completion_rate * 100, 2),
            'recentPerformance': round(recent_performance * 100, 2),
            'averageCompletionTime': round(behavior.get('averageCompletionTime', 0), 2),
            'lastActivity': behavior.get('lastActivity'),
            'lastTaskDifficulty': behavior.get('lastTaskDifficulty'),
            'streak': self._calculate_streak(behavior['completionHistory'])
        }
    
    def _calculate_streak(self, completion_history):
        """Calculate current completion streak"""
        streak = 0
        for completed in reversed(completion_history):
            if completed:
                streak += 1
            else:
                break
        return streak
    
    def get_all_tasks(self):
        """Get all tasks from database (for testing/admin)"""
        all_tasks = []
        for difficulty, tasks in self.task_database.items():
            all_tasks.extend(tasks)
        return all_tasks
