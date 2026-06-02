# TomatoGuard - AI-Powered Tomato Disease Detection System

🍅 **An intelligent system for detecting tomato plant diseases using deep learning and computer vision.**

## Overview
TomatoGuard is a comprehensive web application that helps farmers identify tomato plant diseases through AI-powered image analysis. The system includes role-based access for Farmers, Agricultural Officers, and District IT Admins.

## Features

### 🌾 For Farmers
- **Disease Detection**: Upload tomato leaf images for instant AI diagnosis
- **Treatment Recommendations**: Get detailed treatment and prevention advice
- **Prediction History**: Track all your disease analyses
- **User Profile**: View your activity statistics and download reports
- **Bilingual Support**: English and Kinyarwanda interface

### 👨‍🌾 For Agricultural Officers
- **Dashboard**: Monitor disease trends in your sector
- **Farmer Management**: View and manage farmers in your area
- **Treatment Updates**: Edit disease descriptions and recommendations
- **District Reports**: Submit formal reports to district administration
- **Disease Analytics**: View disease distribution and trends

### 👑 For District IT Admins
- **User Management**: Register officers and manage all users
- **System Overview**: Monitor overall system performance
- **Report Management**: View reports from all officers

## Technical Stack

### Backend
- **Framework**: Python Flask
- **Database**: MySQL
- **ML Model**: TensorFlow/Keras with MobileNetV2
- **Authentication**: JWT tokens with role-based access
- **Email**: SMTP integration for notifications

### Frontend
- **Framework**: React.js
- **Styling**: Custom CSS with modern design
- **Language**: Bilingual support (English/Kinyarwanda)
- **Components**: Modular React components

### AI/ML
- **Architecture**: MobileNetV2-based CNN
- **Classes**: 6 tomato disease categories + healthy
- **Training**: Data augmentation for better generalization
- **Accuracy**: 82%+ training accuracy, 52%+ validation accuracy

## Installation

### Prerequisites
- Python 3.8+
- Node.js 16+
- MySQL 8.0+
- Git

### Important Note: Large Files
Due to GitHub's file size limits, the following files are not included in this repository:
- **ML Model Files** (*.h5, *.keras): ~111MB each
- **Dataset Files** (Dataset.zip, tomato_dataset.zip): ~102MB each

**To get the complete project:**
1. Clone this repository for the code
2. Contact the project maintainer for the ML models and datasets
3. Place the model files in the project root directory
4. Extract datasets to the `Dataset/` folder

### Backend Setup
1. **Install Python dependencies:**
   ```bash
   pip install -r backend_requirements.txt
   ```

2. **Configure environment variables:**
   Create a `.env` file with:
   ```env
   DB_HOST=localhost
   DB_USER=root
   DB_PASSWORD=your_password
   DB_NAME=tomato_db
   SMTP_HOST=smtp.gmail.com
   SMTP_PORT=587
   SMTP_USER=your_email@gmail.com
   SMTP_PASSWORD=your_app_password
   ```

3. **Run the backend:**
   ```bash
   python backend_app.py
   ```

### Frontend Setup
1. **Navigate to frontend directory:**
   ```bash
   cd frontends
   ```

2. **Install dependencies:**
   ```bash
   npm install
   ```

3. **Start the development server:**
   ```bash
   npm start
   ```

### Database Setup
The database will be automatically created when you first run the backend. Default admin credentials:
- **Email**: admin@gmail.com
- **Password**: admin123

## Disease Classes
The AI model can detect the following tomato diseases:

1. **Tomato Bacterial Spot** - Brown spots with yellow halos
2. **Tomato Early Blight** - Dark concentric rings on leaves
3. **Tomato Late Blight** - Water-soaked lesions with white mold
4. **Tomato Leaf Mold** - Yellow patches with olive mold
5. **Tomato Septoria Leaf Spot** - Small circular spots with dark borders
6. **Healthy** - No disease detected

## Project Structure
```
├── backend_app.py              # Main Flask application
├── frontends/                  # React frontend
│   ├── src/
│   │   └── App.jsx            # Main React component
│   └── package.json
├── Dataset/                    # Training dataset (not included in repo)
│   ├── train/
│   └── val/
├── *.h5                       # Trained ML models
├── train_improved_model.py     # Model training script
└── requirements files
```

## Development Team
- **Rebecca HIMBAZWA** - Lead Developer
- **Institution**: University/College Name
- **Year**: 2026

## License
This project is developed for educational purposes.

## Support
For technical support or questions:
- Contact agricultural officers through the platform
- Email: support@tomatoguard.rw

---
**Built with ❤️ for Rwandan farmers**