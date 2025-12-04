from django.core.management.base import BaseCommand
from chatbot.models import Course

class Command(BaseCommand):
    help = 'Populate database with sample course data'

    def handle(self, *args, **options):
        courses_data = [
            {
                'name': 'Python for Beginners',
                'description': 'Learn Python programming from scratch. Perfect for beginners with no prior coding experience.',
                'duration': '8 weeks',
                'fees': '5999',
                'syllabus': 'Variables and Data Types, Control Flow, Functions, Lists and Dictionaries, File Handling, Object-Oriented Programming, Error Handling, Libraries and Modules',
                'timing': 'Monday & Wednesday, 6:00 PM - 8:00 PM',
                'instructor': 'John Smith',
                'prerequisites': 'None'
            },
            {
                'name': 'Web Development with Django',
                'description': 'Master Django framework to build scalable web applications. Learn MVC architecture and best practices.',
                'duration': '12 weeks',
                'fees': '9999',
                'syllabus': 'Django Basics, Models and Databases, Views and URLs, Templates, Forms and Validation, Authentication, REST APIs, Deployment',
                'timing': 'Tuesday & Thursday, 7:00 PM - 9:00 PM',
                'instructor': 'Sarah Johnson',
                'prerequisites': 'Basic Python knowledge'
            },
            {
                'name': 'JavaScript Essentials',
                'description': 'Complete JavaScript course covering ES6+, DOM manipulation, and modern JavaScript practices.',
                'duration': '10 weeks',
                'fees': '6999',
                'syllabus': 'JavaScript Basics, ES6 Features, DOM Manipulation, Events, Async Programming, Promises, Fetch API, Modern Tools',
                'timing': 'Monday, Wednesday & Friday, 5:00 PM - 6:30 PM',
                'instructor': 'Mike Chen',
                'prerequisites': 'HTML and CSS basics'
            },
            {
                'name': 'Data Science with Python',
                'description': 'Learn data analysis, visualization, and machine learning using Python libraries like Pandas, NumPy, and Scikit-learn.',
                'duration': '14 weeks',
                'fees': '11999',
                'syllabus': 'NumPy and Pandas, Data Visualization, Statistical Analysis, Machine Learning Basics, Supervised Learning, Unsupervised Learning, Real-world Projects',
                'timing': 'Saturday & Sunday, 10:00 AM - 12:00 PM',
                'instructor': 'Dr. Emily Watson',
                'prerequisites': 'Python programming knowledge'
            },
            {
                'name': 'React.js Masterclass',
                'description': 'Build modern, interactive user interfaces with React. Learn hooks, state management, and component architecture.',
                'duration': '10 weeks',
                'fees': '8999',
                'syllabus': 'React Basics, JSX, Components, Props and State, Hooks, Context API, Redux, Routing, Performance Optimization',
                'timing': 'Tuesday & Thursday, 6:30 PM - 8:30 PM',
                'instructor': 'Alex Rodriguez',
                'prerequisites': 'JavaScript fundamentals'
            },
            {
                'name': 'Database Design and SQL',
                'description': 'Master relational databases and SQL. Learn database design principles, normalization, and query optimization.',
                'duration': '8 weeks',
                'fees': '6999',
                'syllabus': 'Database Concepts, SQL Basics, Advanced Queries, Joins, Indexing, Transactions, Stored Procedures, Performance Tuning',
                'timing': 'Monday & Wednesday, 7:00 PM - 8:30 PM',
                'instructor': 'Robert Lee',
                'prerequisites': 'Basic programming knowledge'
            },
            {
                'name': 'Mobile App Development with Flutter',
                'description': 'Create beautiful, natively compiled applications for iOS and Android using Flutter and Dart.',
                'duration': '12 weeks',
                'fees': '10999',
                'syllabus': 'Dart Basics, Flutter Widgets, State Management, Navigation, APIs Integration, Firebase, Publishing Apps',
                'timing': 'Wednesday & Friday, 6:00 PM - 8:00 PM',
                'instructor': 'Lisa Park',
                'prerequisites': 'Object-oriented programming basics'
            },
            {
                'name': 'Cloud Computing with AWS',
                'description': 'Learn Amazon Web Services fundamentals. Deploy, manage, and scale applications on AWS cloud.',
                'duration': '10 weeks',
                'fees': '9999',
                'syllabus': 'AWS Basics, EC2, S3, RDS, Lambda, VPC, IAM, CloudFront, Monitoring and Logging, Cost Optimization',
                'timing': 'Tuesday & Thursday, 7:30 PM - 9:00 PM',
                'instructor': 'David Kumar',
                'prerequisites': 'Basic Linux and networking knowledge'
            },
            {
                'name': 'UI/UX Design Fundamentals',
                'description': 'Learn design principles, user research, wireframing, and prototyping for creating amazing user experiences.',
                'duration': '8 weeks',
                'fees': '7999',
                'syllabus': 'Design Principles, User Research, Wireframing, Prototyping, Visual Design, Usability Testing, Design Tools',
                'timing': 'Saturday, 2:00 PM - 4:00 PM',
                'instructor': 'Jessica Martinez',
                'prerequisites': 'None'
            },
            {
                'name': 'DevOps and CI/CD',
                'description': 'Master DevOps practices, containerization with Docker, orchestration with Kubernetes, and CI/CD pipelines.',
                'duration': '12 weeks',
                'fees': '11999',
                'syllabus': 'Linux Basics, Docker, Kubernetes, Jenkins, GitLab CI, Monitoring, Logging, Infrastructure as Code',
                'timing': 'Monday & Wednesday, 8:00 PM - 9:30 PM',
                'instructor': 'Thomas Anderson',
                'prerequisites': 'Linux and programming experience'
            }
        ]

        for course_data in courses_data:
            course, created = Course.objects.get_or_create(
                name=course_data['name'],
                defaults=course_data
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f'Created course: {course.name}'))
            else:
                self.stdout.write(self.style.WARNING(f'Course already exists: {course.name}'))

        self.stdout.write(self.style.SUCCESS('Successfully populated courses'))
