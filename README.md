# Ephira Labs

A modern, sleek website for Ephira Labs - a medical device startup specializing in intelligent air quality monitoring for healthcare facilities.

## About

Ephira Labs develops innovative healthcare monitoring solutions. Our flagship product is an in-room air quality sensor that uses advanced chemical detection technology and AI algorithms to detect when patients require assistance, providing timely alerts to caregivers while preserving patient dignity.

## Features

- **Modern Design**: Sleek, high-tech dark theme with gradient accents
- **Responsive**: Works seamlessly on all devices
- **Pilot Study Signup**: Integrated form to collect applications for the pilot program
- **Admin Panel**: Manage pilot study applications through Django admin
- **Animated Elements**: Engaging sensor visualizations and smooth transitions

## Pages

- **Home**: Hero section, product features, and call-to-action
- **About**: Company mission, values, technology, and team
- **Shop**: Detailed product specifications and features
- **Contact**: Pilot study application form with FAQ

## Tech Stack

- **Backend**: Django 5.2.8
- **Frontend**: HTML5, CSS3 (Custom modern design)
- **Database**: SQLite (development)
- **Fonts**: Inter, Space Grotesk

## Installation

1. Clone the repository:
```bash
git clone https://github.com/YOUR_USERNAME/ephira-labs.git
cd ephira-labs
```

2. Create and activate virtual environment:
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install django
```

4. Run migrations:
```bash
python manage.py migrate
```

5. Create a superuser (optional, for admin access):
```bash
python manage.py createsuperuser
```

6. Run the development server:
```bash
python manage.py runserver
```

7. Visit `http://localhost:8000` in your browser

## Admin Panel

Access the admin panel at `http://localhost:8000/admin` to view and manage pilot study signups.

## Project Structure

```
ephira_labs/
├── config/              # Django project settings
├── website/             # Main application
│   ├── models.py        # PilotStudySignup model
│   ├── views.py         # Page views
│   ├── templates/       # HTML templates
│   ├── admin.py         # Admin configuration
│   └── urls.py          # URL routing
├── static/
│   └── css/
│       └── style.css    # Custom styling
├── manage.py            # Django management script
└── README.md
```

## Model

### PilotStudySignup

Stores information from pilot program applications:
- Contact information (name, email, phone)
- Organization details (name, type, job title)
- Additional information (number of rooms, message)
- Timestamp

## Design Philosophy

The website features a modern, high-tech aesthetic with:
- Dark background with cyan/purple gradient accents
- Animated sensor visualizations
- Smooth hover effects and transitions
- Professional medical device presentation
- Focus on clarity and user experience

## Contributing

This project was created for Ephira Labs. For questions or contributions, please contact the team.

## License

Copyright © 2025 Ephira Labs. All rights reserved.
