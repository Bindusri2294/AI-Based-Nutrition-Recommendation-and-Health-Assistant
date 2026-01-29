# AI-Based Nutrition Recommendation and Health Assistant

A Flask-based web application that provides personalized nutrition recommendations, health assessments, and diet planning powered by artificial intelligence. The platform uses the Groq API to deliver intelligent health guidance and dietary suggestions tailored to individual user needs.

## 🌟 Features

- **User Authentication**: Secure user registration and login system with password hashing
- **Health Assessment**: Comprehensive health evaluation including BMI calculation, activity level tracking, and health condition monitoring
- **AI Chatbot**: Intelligent chatbot powered by Groq API for nutrition and health-related queries
- **Personalized Diet Recommendations**: Algorithm-driven meal plans based on:
  - Age, weight, height, and gender
  - BMI and fitness goals
  - Activity levels
  - Health conditions and diseases
  - Dietary restrictions and allergies
  - Preferred cuisines
- **Health Calendar**: Visual calendar to track health assessments and meal plans
- **Profile Management**: User profiles with health history and progress tracking
- **Admin Panel**: Administrative dashboard for managing users and system settings
- **Daily Meal Plans**: Customized meal schedules with nutritional information
- **Health Conditions Database**: Support for various health conditions including diabetes, heart disease, hypertension, etc.

## 🛠️ Tech Stack

- **Backend**: Flask, Flask-Login, Flask-SQLAlchemy, Flask-Migrate
- **Database**: SQLite
- **AI Integration**: Groq API
- **Frontend**: HTML, CSS, JavaScript
- **Security**: Werkzeug (password hashing)
- **Data Processing**: Pandas
- **Environment Management**: Python-dotenv

## 📋 Requirements

```
flask
flask-login
flask-sqlalchemy
flask-migrate
python-dotenv
werkzeug
groq
alembic
pandas
```

## 🚀 Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- Groq API key

### Step-by-Step Setup

1. **Clone the repository**
```bash
git clone https://github.com/Bindusri2294/AI-Based-Nutrition-Recommendation-and-Health-Assistant.git
cd "AI-Based Nutrition Recommendation and Health Assistant"
```

2. **Create a virtual environment** (optional but recommended)
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Set up environment variables**
Create a `.env` file in the project root:
```
GROQ_API_KEY=your_groq_api_key_here
FLASK_ENV=development
SECRET_KEY=your_secret_key_here
```

5. **Initialize the database**
```bash
python init_db.py
```

6. **Run the application**
```bash
python app.py
```

The application will be available at `http://localhost:5000`

## 📁 Project Structure

```
AI-Based Nutrition Recommendation and Health Assistant/
├── app.py                          # Main Flask application
├── chatbot.py                      # AI chatbot integration with Groq API
├── models.py                       # Database models
├── database.py                     # Database configuration
├── init_db.py                      # Database initialization
├── create_db.py                    # Database creation script
├── check_db.py                     # Database checking utilities
├── test_groq_api.py                # Groq API testing
├── requirements.txt                # Project dependencies
├── diet_recommendations_dataset.csv # Diet recommendations data
├── static/
│   ├── css/
│   │   └── style.css              # Application styling
│   ├── js/
│   │   └── chat.js                # Chat functionality
│   ├── images/                     # Application images
│   └── uploads/                    # User uploads (profile pictures)
├── templates/
│   ├── base.html                  # Base template
│   ├── home.html                  # Home page
│   ├── login.html                 # Login page
│   ├── register.html              # Registration page
│   ├── profile.html               # User profile
│   ├── health_assessment.html     # Health assessment form
│   ├── health_results.html        # Health assessment results
│   ├── health_calendar.html       # Health tracking calendar
│   ├── ai_chat.html               # AI chatbot interface
│   ├── chat.html                  # Chat interface
│   ├── about.html                 # About page
│   └── admin.html                 # Admin dashboard
└── instance/
    └── site.db                    # SQLite database
```

## 🔧 Configuration

### Database Models

**User Model**
- Username, Email, Password (hashed)
- Admin privileges
- Health information (age, weight, height, gender, activity level)
- Health conditions and dietary restrictions
- Health goals and target weight

**HealthAssessment Model**
- Comprehensive health metrics (BMI, daily calories, etc.)
- Disease type tracking
- Allergies and preferred cuisine
- BMI category classification
- Expected weight loss/gain timeline

**DailyMealPlan Model**
- Date-specific meal plans
- Nutritional information
- Completion status
- User notes

**Chat Model**
- User messages and AI responses
- Conversation history
- Timestamps

## 💡 Usage

### 1. User Registration and Profile Setup
- Create a new account
- Complete health assessment form
- Set dietary preferences and restrictions
- Define fitness goals

### 2. Get Health Recommendations
- View personalized diet recommendations
- Check daily meal plans
- Track health metrics and progress
- Review BMI and health status

### 3. AI Chatbot
- Ask nutrition and health-related questions
- Get personalized health guidance
- Receive dietary advice based on your profile
- Track conversation history

### 4. Health Calendar
- View health assessments timeline
- Track meal plans
- Monitor progress over time

### 5. Admin Functions
- Manage user accounts
- View system analytics
- Monitor health assessments
- Generate reports

## 🤖 AI Features

The application uses **Groq API** for intelligent chatbot responses:
- Natural language processing for health and nutrition queries
- Context-aware responses based on user health profile
- Multi-turn conversation support
- Health and nutrition-specific knowledge base

## 🔐 Security Features

- Password hashing with Werkzeug
- User authentication with Flask-Login
- Session management
- CSRF protection
- Secure file uploads with validation
- SQL injection prevention with SQLAlchemy ORM

## 📊 Supported Health Conditions

- Diabetes (Type 1 & Type 2)
- Heart Disease
- Hypertension
- High Cholesterol
- Obesity
- Thyroid Disorders
- Kidney Disease
- Liver Disease
- And more...

## 🎯 BMI Categories

- **Underweight**: BMI < 18.5
- **Normal weight**: 18.5 ≤ BMI < 25
- **Overweight**: 25 ≤ BMI < 30
- **Obese**: BMI ≥ 30

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 👤 Author

**Bindusri2294**
- GitHub: [@Bindusri2294](https://github.com/Bindusri2294)
- Repository: [AI-Based-Nutrition-Recommendation-and-Health-Assistant](https://github.com/Bindusri2294/AI-Based-Nutrition-Recommendation-and-Health-Assistant)

## 🙏 Acknowledgments

- Groq API for providing powerful AI capabilities
- Flask framework and community
- SQLAlchemy for database ORM
- All contributors and users of this project

## 📞 Support

For support, email or create an issue on GitHub:
- GitHub Issues: [Create an Issue](https://github.com/Bindusri2294/AI-Based-Nutrition-Recommendation-and-Health-Assistant/issues)

## 🔮 Future Enhancements

- [ ] Mobile application (iOS/Android)
- [ ] Advanced analytics and health tracking
- [ ] Integration with fitness wearables
- [ ] Recipe suggestions with nutritional breakdown
- [ ] Grocery list generation
- [ ] Multi-language support
- [ ] Machine learning for better recommendations
- [ ] Video tutorials and educational content
- [ ] Community features and user forums
- [ ] Payment integration for premium features

## ⚠️ Disclaimer

This application provides general health information and recommendations. It should not be considered as professional medical advice. Always consult with a qualified healthcare provider before making significant changes to your diet or health routine.

---

**Last Updated**: January 2026

**Status**: Active Development

---

Made with ❤️ by Bindusri2294
