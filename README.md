# Course Information Support Chatbot

A modern, fully responsive Course Information Support Chatbot built with Django, Bootstrap, and intelligent keyword-based NLP-like functionality. The system features a beautiful chat interface, secure admin panel for course management, and bulk import capabilities.

## Features

### Chatbot Interface
- **Modern Chat UI**: Clean, responsive design with gradient colors (no blue or black)
- **Intelligent Intent Detection**: Keyword-based pattern matching for detecting user intent (fees, duration, syllabus, timing, description, prerequisites, instructor)
- **Smart Course Matching**: Fuzzy matching and partial matching for course name detection
- **Real-time Responses**: Instant responses generated from database
- **Mobile Responsive**: Fully optimized for desktop, tablet, and mobile devices
- **Quick Actions**: Predefined quick action buttons for common queries

### Admin Panel
- **Secure Authentication**: Login-based admin access with Django authentication
- **Course Management**: Add, edit, and delete courses
- **Bulk Import**: Import courses from Excel files
- **Dashboard**: View all courses with statistics
- **Responsive Admin Interface**: Works seamlessly on all devices

### Database
- **SQLite Database**: Lightweight and easy to set up
- **Sample Data**: Pre-populated with 10 sample courses
- **Extensible Schema**: Easy to add more course attributes

## Project Structure

```
chatbot_project/
├── chatbot/
│   ├── migrations/
│   ├── management/
│   │   └── commands/
│   │       └── populate_courses.py
│   ├── templates/
│   │   └── chatbot/
│   │       ├── base.html
│   │       ├── chatbot.html
│   │       ├── admin_login.html
│   │       ├── admin_dashboard.html
│   │       ├── add_course.html
│   │       ├── edit_course.html
│   │       └── import_courses.html
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── intent_engine.py
│   └── admin.py
├── chatbot_project/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── manage.py
├── requirements.txt
└── README.md
```

## Installation & Setup

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Apply Migrations
```bash
python manage.py migrate
```

### 3. Populate Sample Data
```bash
python manage.py populate_courses
```

### 4. Create Admin User
```bash
python manage.py createsuperuser
```
Follow the prompts to create an admin account.

### 5. Run Development Server
```bash
python manage.py runserver
```

The application will be available at `http://localhost:8000`

## Usage

### Chatbot Interface
1. Navigate to `http://localhost:8000/`
2. Ask questions about courses in natural language
3. The chatbot will detect intent and course name, then provide relevant information
4. Use quick action buttons for common queries

### Admin Panel
1. Go to `http://localhost:8000/admin/login/`
2. Login with your admin credentials
3. Access the dashboard to manage courses

#### Adding a Course
1. Click "Add New Course" button
2. Fill in all course details
3. Click "Save Course"

#### Editing a Course
1. Click the edit icon next to a course
2. Modify the details
3. Click "Update Course"

#### Deleting a Course
1. Click the delete icon next to a course
2. Confirm the deletion

#### Importing from Excel
1. Click "Import from Excel" button
2. Prepare an Excel file with columns: Course Name, Description, Duration, Fees, Syllabus, Timing, Instructor, Prerequisites
3. Select the file and click "Import Courses"

## Intent Detection

The chatbot detects the following intents:
- **Fees**: Questions about course cost
- **Duration**: Questions about course length
- **Syllabus**: Questions about course content
- **Timing**: Questions about class schedule
- **Description**: General course information
- **Prerequisites**: Questions about requirements
- **Instructor**: Questions about who teaches the course

## Example Queries

- "What is the cost of Python for Beginners?"
- "How long is the Django course?"
- "Tell me about the Web Development course"
- "What are the prerequisites for Data Science?"
- "When does the React course start?"
- "Show me available courses"
- "What's the syllabus for JavaScript?"

## Color Scheme

The application uses a warm, modern color palette:
- **Primary**: #FF6B6B (Red)
- **Secondary**: #FFA500 (Orange)
- **Accent**: #FFD93D (Yellow)
- **Light Background**: #FFF8F0 (Cream)
- **Text**: #2C3E50 (Dark Gray)

## Technologies Used

- **Backend**: Django 5.2.6
- **Frontend**: HTML5, CSS3, Bootstrap 5.3
- **Database**: SQLite3
- **Excel Import**: openpyxl
- **Icons**: Font Awesome 6.4

## API Endpoints

- `GET /` - Chatbot interface
- `POST /api/chat/` - Chat API endpoint
- `GET /admin/login/` - Admin login
- `GET /admin/dashboard/` - Admin dashboard
- `GET /admin/course/add/` - Add course form
- `POST /admin/course/add/` - Save new course
- `GET /admin/course/<id>/edit/` - Edit course form
- `POST /admin/course/<id>/edit/` - Update course
- `GET /admin/course/<id>/delete/` - Delete course
- `GET /admin/import/` - Import courses form
- `POST /admin/import/` - Process Excel import

## Security Features

- CSRF protection on all forms
- Secure password hashing for admin users
- Login required for admin operations
- Staff-only access to admin panel
- Input validation on all forms

## Responsive Design

The application is fully responsive and works on:
- Desktop (1920px and above)
- Laptop (1024px - 1919px)
- Tablet (768px - 1023px)
- Mobile (320px - 767px)

## Future Enhancements

- Multi-language support
- Advanced NLP with spaCy or NLTK
- User feedback and ratings
- Course enrollment system
- Email notifications
- Analytics dashboard
- API rate limiting
- Caching for performance

## License

This project is open source and available under the MIT License.

## Support

For issues or questions, please create an issue in the repository.
