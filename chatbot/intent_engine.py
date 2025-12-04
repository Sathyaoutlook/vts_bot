import re
from typing import Tuple, List, Optional
from difflib import SequenceMatcher
from .models import Course

class IntentDetector:
    """Keyword-based intent detection engine"""
    
    INTENT_PATTERNS = {
        'fees': [
            r'\b(cost|price|fee|fees|charge|charges|how much|expense|payment)\b',
            r'\b(what.*cost|how.*expensive|price.*course)\b'
        ],
        'duration': [
            r'\b(duration|how long|length|weeks|months|days|timeline)\b',
            r'\b(how.*long|time.*take|complete.*course)\b'
        ],
        'syllabus': [
            r'\b(syllabus|curriculum|content|topics|modules|chapters|what.*teach)\b',
            r'\b(course.*content|what.*cover|subjects)\b'
        ],
        'timing': [
            r'\b(timing|schedule|when|start|batch|class.*time|timing)\b',
            r'\b(when.*start|class.*schedule|available.*time)\b'
        ],
        'description': [
            r'\b(about|describe|tell.*about|what.*course|overview|introduction)\b',
            r'\b(course.*description|general.*info|details)\b'
        ],
        'prerequisites': [
            r'\b(prerequisite|requirement|qualify|eligible|need.*know|background)\b',
            r'\b(what.*need|before.*course|prior.*knowledge)\b'
        ],
        'instructor': [
            r'\b(instructor|teacher|trainer|who.*teach|taught.*by)\b',
            r'\b(course.*instructor|who.*conduct)\b'
        ]
    }

    @staticmethod
    def detect_intent(query: str) -> str:
        """Detect the intent from user query"""
        query_lower = query.lower().strip()
        
        for intent, patterns in IntentDetector.INTENT_PATTERNS.items():
            for pattern in patterns:
                if re.search(pattern, query_lower):
                    return intent
        
        return 'description'

    @staticmethod
    def extract_course_names(query: str) -> List[str]:
        """Extract potential course names from query"""
        courses = Course.objects.all()
        found_courses = []
        query_lower = query.lower()
        
        for course in courses:
            if course.name.lower() in query_lower:
                found_courses.append(course.name)
        
        return found_courses

    @staticmethod
    def find_best_match_course(query: str) -> Optional[Course]:
        """Find the best matching course for the query using fuzzy matching"""
        courses = Course.objects.all()
        query_lower = query.lower()
        query_words = query_lower.split()
        
        # Exact match first
        for course in courses:
            if course.name.lower() == query_lower:
                return course
        
        # Partial match - check if course name is in query
        for course in courses:
            if course.name.lower() in query_lower:
                return course
        
        # Check if any word from course name is in query (for partial matches like "Django")
        for course in courses:
            course_words = course.name.lower().split()
            for word in course_words:
                if len(word) > 2 and word in query_lower:
                    return course
        
        # Fuzzy match - check if course name words appear in query
        for course in courses:
            course_words = course.name.lower().split()
            if len(course_words) > 0 and all(word in query_lower for word in course_words):
                return course
        
        # Similarity-based fuzzy matching for typos - check each word
        best_match = None
        best_ratio = 0.55  # Minimum 55% similarity
        
        for course in courses:
            course_name_lower = course.name.lower()
            course_words = course_name_lower.split()
            
            # Check similarity with full course name
            ratio = SequenceMatcher(None, query_lower, course_name_lower).ratio()
            
            # Also check similarity with individual words
            for course_word in course_words:
                for query_word in query_words:
                    word_ratio = SequenceMatcher(None, query_word, course_word).ratio()
                    if word_ratio > 0.7:  # 70% match on individual words
                        ratio = max(ratio, word_ratio)
            
            if ratio > best_ratio:
                best_ratio = ratio
                best_match = course
        
        return best_match
    
    @staticmethod
    def find_similar_courses(query: str, limit: int = 5) -> List[Course]:
        """Find similar courses based on fuzzy matching"""
        courses = Course.objects.all()
        query_lower = query.lower()
        
        # Calculate similarity scores
        scored_courses = []
        for course in courses:
            course_name_lower = course.name.lower()
            ratio = SequenceMatcher(None, query_lower, course_name_lower).ratio()
            scored_courses.append((course, ratio))
        
        # Sort by score and return top matches
        scored_courses.sort(key=lambda x: x[1], reverse=True)
        return [course for course, score in scored_courses[:limit] if score > 0.3]


class ResponseGenerator:
    """Generate responses based on intent and course data"""
    
    RESPONSE_TEMPLATES = {
        'fees': "💰 Fees: ₹{fees}",
        'duration': "⏱️ Duration: {duration}",
        'syllabus': "📚 Syllabus:\n{syllabus}",
        'timing': "🕐 Timing: {timing}",
        'description': "📖 {course_name}\n\n{description}",
        'prerequisites': "✅ Prerequisites:\n{prerequisites}",
        'instructor': "👨‍🏫 Instructor: {instructor}"
    }

    @staticmethod
    def generate_response(query: str, last_course: Optional[str] = None) -> str:
        """Generate response based on query"""
        from .models import Communication
        
        query_lower = query.lower().strip()
        
        # Check for admin-controlled communications first
        comm = Communication.objects.filter(
            trigger_keyword__iexact=query_lower,
            is_active=True
        ).first()
        
        if comm:
            return comm.message
        
        # Check if a specific course name is mentioned
        course = IntentDetector.find_best_match_course(query)
        has_specific_course = course is not None
        
        # If no course found but we have a last course context, use it for option clicks
        if not has_specific_course and last_course:
            course = Course.objects.filter(name=last_course).first()
            has_specific_course = course is not None
        
        # Check for list/available courses queries
        if any(word in query_lower for word in ['list', 'available', 'show all', 'all courses']):
            return ResponseGenerator.list_all_courses()
        
        # Check for fees query
        if any(word in query_lower for word in ['fee', 'cost', 'price', 'charge']):
            if has_specific_course:
                intent = 'fees'
                return ResponseGenerator._format_response(intent, course)
            else:
                return ResponseGenerator.list_all_fees()
        
        # Check for duration query
        if any(word in query_lower for word in ['duration', 'how long', 'length']):
            if has_specific_course:
                intent = 'duration'
                return ResponseGenerator._format_response(intent, course)
            else:
                return ResponseGenerator.list_all_durations()
        
        # Check for syllabus query
        if any(word in query_lower for word in ['syllabus', 'curriculum', 'content', 'topics']):
            if has_specific_course:
                intent = 'syllabus'
                return ResponseGenerator._format_response(intent, course)
            else:
                return ResponseGenerator.list_all_syllabus()
        
        # Check for timing query
        if any(word in query_lower for word in ['timing', 'schedule', 'when', 'time']):
            if has_specific_course:
                intent = 'timing'
                return ResponseGenerator._format_response(intent, course)
            else:
                return ResponseGenerator.list_all_timing()
        
        # Check for prerequisites query
        if any(word in query_lower for word in ['prerequisite', 'requirement', 'qualify']):
            if has_specific_course:
                intent = 'prerequisites'
                return ResponseGenerator._format_response(intent, course)
            else:
                return "Please specify which course you want to know prerequisites for."
        
        # Check for instructor query
        if any(word in query_lower for word in ['instructor', 'teacher', 'trainer']):
            if has_specific_course:
                intent = 'instructor'
                return ResponseGenerator._format_response(intent, course)
            else:
                return "Please specify which course you want to know the instructor for."
        
        # If specific course name is mentioned, get that course's details
        if has_specific_course:
            intent = IntentDetector.detect_intent(query)
            return ResponseGenerator._format_response(intent, course)
        
        return "I couldn't find information about that course. Could you please specify which course you're interested in?"

    @staticmethod
    def _format_response(intent: str, course: Course) -> str:
        """Format response based on intent and course data"""
        template = ResponseGenerator.RESPONSE_TEMPLATES.get(intent, ResponseGenerator.RESPONSE_TEMPLATES['description'])
        
        try:
            # Clean fees - remove currency symbols if present
            fees = str(course.fees or "Not specified").replace('$', '').replace('₹', '').strip()
            
            response = template.format(
                course_name=course.name,
                fees=fees,
                duration=course.duration or "Not specified",
                syllabus=course.syllabus or "Not specified",
                timing=course.timing or "Not specified",
                description=course.description or "Not specified",
                prerequisites=course.prerequisites or "Not specified",
                instructor=course.instructor or "Not specified"
            )
            
            # Add contextual options after course details
            response += f"\n\n[OPTIONS]"
            response += f"\nFees|Duration|Syllabus|Timing|Prerequisites|Instructor"
            
            return response
        except Exception as e:
            return f"I found {course.name}, but encountered an error retrieving details. Please try again."

    @staticmethod
    def list_all_courses() -> str:
        """Generate a list of all available courses"""
        courses = Course.objects.all()
        if not courses:
            return "No courses available at the moment."
        
        course_list = "\n".join([f"🎓 {course.name}" for course in courses])
        return f"📚 Available Courses:\n\n{course_list}"

    @staticmethod
    def list_all_fees() -> str:
        """Generate a list of all courses with their fees"""
        courses = Course.objects.all()
        if not courses:
            return "No courses available at the moment."
        
        course_list = "\n".join([f"🎓 {course.name}\n   💰 ₹{course.fees}" for course in courses])
        return f"💵 Course Fees:\n\n{course_list}"

    @staticmethod
    def list_all_durations() -> str:
        """Generate a list of all courses with their duration"""
        courses = Course.objects.all()
        if not courses:
            return "No courses available at the moment."
        
        course_list = "\n".join([f"🎓 {course.name}\n   ⏱️ {course.duration}" for course in courses])
        return f"⏰ Course Durations:\n\n{course_list}"

    @staticmethod
    def list_all_syllabus() -> str:
        """Generate a list of all courses with their syllabus"""
        courses = Course.objects.all()
        if not courses:
            return "No courses available at the moment."
        
        course_list = "\n".join([f"🎓 {course.name}\n   📚 {course.syllabus}" for course in courses])
        return f"📖 Course Syllabus:\n\n{course_list}"

    @staticmethod
    def list_all_timing() -> str:
        """Generate a list of all courses with their timing"""
        courses = Course.objects.all()
        if not courses:
            return "No courses available at the moment."
        
        course_list = "\n".join([f"🎓 {course.name}\n   🕐 {course.timing}" for course in courses])
        return f"🕒 Course Timing:\n\n{course_list}"
