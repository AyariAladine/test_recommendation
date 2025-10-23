class UserProfile:
    def __init__(self, user_id, experience, skill_level, age, time_spent_coding, 
                 motivation, activity_level, completion_rate=0.7, engagement_score=50):
        self.user_id = user_id
        self.experience = experience  # 'new', 'intermediate', 'expert'
        self.skill_level = skill_level  # 1-10
        self.age = age
        self.time_spent_coding = time_spent_coding  # hours per week
        self.motivation = motivation  # 'high', 'medium', 'low'
        self.activity_level = activity_level  # 'active', 'inactive'
        self.completion_rate = completion_rate  # 0.0 - 1.0
        self.engagement_score = engagement_score  # 0-100
    
    def get_experience_encoded(self):
        """Convert experience to numeric value"""
        mapping = {'new': 1, 'intermediate': 2, 'expert': 3}
        return mapping.get(self.experience, 1)
    
    def get_motivation_encoded(self):
        """Convert motivation to numeric value"""
        mapping = {'high': 3, 'medium': 2, 'low': 1}
        return mapping.get(self.motivation, 2)
    
    def get_activity_encoded(self):
        """Convert activity level to numeric value"""
        return 1 if self.activity_level == 'active' else 0
    
    def get_age_group(self):
        """Categorize age into groups"""
        if self.age < 18:
            return 'teen'
        elif self.age < 25:
            return 'young_adult'
        elif self.age < 40:
            return 'adult'
        else:
            return 'senior'
    
    def get_feature_vector(self):
        """Get numeric feature vector for ML model"""
        return [
            self.get_experience_encoded(),
            self.skill_level,
            self.age,
            self.time_spent_coding,
            self.get_motivation_encoded(),
            self.get_activity_encoded(),
            self.completion_rate * 100,
            self.engagement_score
        ]
    
    def to_dict(self):
        """Convert profile to dictionary"""
        return {
            'userId': self.user_id,
            'experience': self.experience,
            'skillLevel': self.skill_level,
            'age': self.age,
            'timeSpentCoding': self.time_spent_coding,
            'motivation': self.motivation,
            'activityLevel': self.activity_level,
            'completionRate': self.completion_rate,
            'engagementScore': self.engagement_score,
            'ageGroup': self.get_age_group()
        }
