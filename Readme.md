# BlazeQuiz - Medical Quiz Application

A comprehensive medical quiz application built with Python and CustomTkinter that provides randomized questions, tracks user performance, and displays a competitive leaderboard.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![CustomTkinter](https://img.shields.io/badge/CustomTkinter-5.0+-green.svg)
![License](https://img.shields.io/badge/License-SJBSVM-yellow.svg)

## 📋 Table of Contents

- [Features](#features)
- [Installation](#installation)
- [Project Structure](#project-structure)
- [Backend Architecture](#backend-architecture)
- [Frontend Architecture](#frontend-architecture)
- [CSV Data Structures](#csv-data-structures)
- [Usage](#usage)
- [Configuration](#configuration)
- [Contributing](#contributing)

## ✨ Features

- 🎯 **Randomized Questions**: 10 questions randomly selected from a large question bank
- 👤 **User Authentication**: Name-based login system
- 📊 **Real-time Score Tracking**: Live score updates as you answer questions
- 🏆 **Leaderboard System**: Competitive ranking of all quiz attempts
- 💾 **Persistent Storage**: All results saved to CSV for historical tracking
- 🎨 **Modern UI**: Clean, intuitive interface built with CustomTkinter
- ✅ **Visual Feedback**: Color-coded correct/incorrect answers
- 📈 **Progress Tracking**: Visual progress bar and question navigation

## 🚀 Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

### Step 1: Clone the Repository

```bash
git clone https://github.com/yourusername/BlazeQuiz.git
cd BlazeQuiz
```

### Step 2: Install Required Packages

```bash
pip install customtkinter
```

### Step 3: Prepare Data Files

Ensure you have the following CSV files in your project directory:

1. **validation.csv** - Question bank (input)
2. **quiz_results.csv** - Results storage (auto-created)

## 📁 Project Structure

```
BlazeQuiz/
│
├── main.py                 # Main application file
├── manager.py              # Backend question manager
├── validation.csv          # Question bank database
├── quiz_results.csv        # Results storage (auto-generated)
├── README.md              # This file
└── requirements.txt       # Python dependencies
```

## 🔧 Backend Architecture

### Question Manager (`manager.py`)

The backend is responsible for loading and randomizing questions from the question bank.

#### Key Function: `questions()`

```python
def questions():
    with open("validation.csv","r",encoding="utf-8") as file:
        reader=csv.reader(file)
        lst=list(reader)
        dataset_len=len(lst)
        range_num=randint(1,dataset_len-20)
        question_set=[]
        for i in range(range_num,range_num+11):
            question_set.append(lst[i])
```

**How it works:**

1. **File Reading**: Opens `validation.csv` with UTF-8 encoding
2. **Data Loading**: Converts CSV to a list structure
3. **Random Selection**: Generates a random starting point in the dataset
4. **Question Extraction**: Selects 11 consecutive rows (index 0-10, where 0 is skipped in processing)

#### Data Processing

```python
    question_lst=[]
    for i in range(1,11):
        temp_dic={
        "question":question_set[i][1],
        "reference":question_set[i][9],
        "options": [
            question_set[i][2],
            question_set[i][3],
            question_set[i][4],
            question_set[i][5],
        ],
        "correct": question_set[i][6]
        }
        question_lst.append(temp_dic)
    return question_lst
```

**Data Transformation:**
- Converts CSV rows into structured dictionaries
- Each question contains: question text, reference, 4 options, and correct answer index
- Returns a list of 10 question dictionaries

### Results Storage System

#### CSV Initialization

```python
def initialize_csv(self):
    """Initialize CSV file with headers if it doesn't exist"""
    if not os.path.exists(self.csv_file):
        with open(self.csv_file, 'w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(['Name', 'Score', 'Correct Answers', 
                           'Total Questions', 'Date', 'Time'])
```

#### Saving Results

```python
def save_result(self, name, score, correct, total):
    """Save quiz result to CSV file"""
    now = datetime.now()
    date_str = now.strftime("%Y-%m-%d")
    time_str = now.strftime("%H:%M:%S")
    
    with open(self.csv_file, 'a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([name, f"{score:.1f}", correct, total, 
                        date_str, time_str])
```

#### Loading Leaderboard

```python
def get_leaderboard(self, limit=10):
    """Get top scores from CSV file"""
    if not os.path.exists(self.csv_file):
        return []
    
    results = []
    with open(self.csv_file, 'r') as file:
        reader = csv.DictReader(file)
        for row in reader:
            try:
                results.append({
                    'name': row['Name'],
                    'score': float(row['Score']),
                    'correct': int(row['Correct Answers']),
                    'total': int(row['Total Questions'])
                })
            except (ValueError, KeyError):
                continue
    
    # Sort by score (descending)
    results.sort(key=lambda x: x['score'], reverse=True)
    return results[:limit]
```

**Key Features:**
- Safe error handling for corrupted data
- Automatic sorting by score
- Configurable result limit (default: top 10)

## 🎨 Frontend Architecture

### Main Application Flow

```
┌─────────────────┐
│   Login Page    │
│  + Leaderboard  │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│   Quiz Page     │
│  (10 Questions) │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Results Page   │
│  + Leaderboard  │
└─────────────────┘
```

### UI Components

#### 1. Login Page

- **Left Panel**: User name input and validation
- **Right Panel**: Real-time leaderboard display
- **Validation**: Minimum 2 characters required

#### 2. Quiz Page

- **Header**: Logo, navigation, and welcome message
- **Left Panel**: 
  - Question display
  - Multiple choice options
  - Navigation buttons (Previous/Next)
  - Progress bar
- **Right Panel**:
  - Score display (live updates)
  - Question list with status indicators

#### 3. Results Page

- **Left Panel**:
  - Personalized congratulations
  - Final score (percentage and count)
  - Performance grade with emoji
  - Restart button
- **Right Panel**:
  - Updated leaderboard with new result

### Visual Feedback System

```python
# Color coding for answers
✅ Correct Answer:   #90EE90 (Light Green)
❌ Incorrect Answer: #FFB6C6 (Light Red)
📍 Current Question: #0066CC (Blue)
⚪ Unanswered:       transparent (Gray text)
```

## 📊 CSV Data Structures

### 1. Question Bank (`validation.csv`)

**Structure:**
```csv
Column Index | Field Name        | Description
-------------|-------------------|----------------------------------
0            | ID                | Unique question identifier
1            | Question Text     | The actual question
2            | Option 1          | First answer choice
3            | Option 2          | Second answer choice
4            | Option 3          | Third answer choice
5            | Option 4          | Fourth answer choice
6            | Correct Answer    | Index of correct option (0-3)
7-8          | (Optional fields) | Additional metadata
9            | Reference         | Reference source or link
```

**Example Row:**
```csv
1,"What is the normal heart rate?","60-80 bpm","80-100 bpm","100-120 bpm","40-60 bpm","1","metadata","info","Reference Range"
```

**Critical Requirements:**
- ✅ Must have at least 20+ rows for random selection
- ✅ UTF-8 encoding required for special characters
- ✅ All 10 columns must be present
- ✅ Correct answer index must be 0-3

### 2. Results Storage (`quiz_results.csv`)

**Structure:**
```csv
Name,Score,Correct Answers,Total Questions,Date,Time
```

**Example Data:**
```csv
Name,Score,Correct Answers,Total Questions,Date,Time
John Doe,80.0,8,10,2024-01-15,14:30:45
Jane Smith,90.0,9,10,2024-01-15,15:22:10
Bob Johnson,70.0,7,10,2024-01-16,09:15:33
```

**Field Descriptions:**

| Field | Type | Description | Example |
|-------|------|-------------|---------|
| Name | String | User's name from login | "John Doe" |
| Score | Float | Percentage score (1 decimal) | "85.0" |
| Correct Answers | Integer | Number of correct answers | "8" |
| Total Questions | Integer | Total questions in quiz | "10" |
| Date | String | Quiz completion date (YYYY-MM-DD) | "2024-01-15" |
| Time | String | Quiz completion time (HH:MM:SS) | "14:30:45" |

**Auto-Generation:**
- File is created automatically on first run
- Headers are written programmatically
- No manual setup required

## 💻 Usage

### Running the Application

```bash
python main.py
```

### User Workflow

1. **Login**
   - Enter your name (minimum 2 characters)
   - View current leaderboard
   - Click "Start Quiz" or press Enter

2. **Taking the Quiz**
   - Read each question carefully
   - Select one option by clicking the radio button
   - Use "Next" to move forward or "Previous" to go back
   - Track your progress with the progress bar
   - Monitor your current score in real-time

3. **Viewing Results**
   - See your personalized results
   - Check your ranking on the leaderboard
   - Click "Restart Quiz" to try again

### Integration with Question Manager

In your main application file:

```python
from manager import questions

# Inside BlazeQuizApp class
def load_questions(self):
    """Load random questions from validation.csv"""
    global quiz_data
    quiz_data = questions()
    # Questions are now loaded and ready to use
```

## ⚙️ Configuration

### Customizing Number of Questions

In `manager.py`, change the range:

```python
# Current: 10 questions
for i in range(1,11):  # Questions 1-10

# Custom: 15 questions
for i in range(1,16):  # Questions 1-15
```

**Note:** Also update `range_num=randint(1,dataset_len-20)` to match your new question count + buffer.

### Customizing Leaderboard Size

```python
# Show top 10 (default)
leaderboard = self.get_leaderboard(limit=10)

# Show top 20
leaderboard = self.get_leaderboard(limit=20)
```

### Customizing Scoring Thresholds

```python
# In show_results() method
if percentage >= 80:      # Excellent
    grade = "Excellent Performance!"
elif percentage >= 60:    # Good
    grade = "Good Job!"
else:                     # Keep Practicing
    grade = "Keep Practicing!"
```

## 🔒 Data Validation

### Input Validation

```python
# Name validation
- Minimum length: 2 characters
- Cannot be empty or whitespace only
- No special character restrictions
```

### CSV Error Handling

```python
try:
    results.append({
        'name': row['Name'],
        'score': float(row['Score']),
        # ... other fields
    })
except (ValueError, KeyError):
    continue  # Skip corrupted rows
```

## 🐛 Troubleshooting

### Common Issues

**1. "FileNotFoundError: validation.csv"**
```bash
Solution: Ensure validation.csv exists in the same directory as main.py
```

**2. "IndexError: list index out of range"**
```bash
Solution: validation.csv must have at least 20+ rows
Check CSV structure matches the expected format
```

**3. "UnicodeDecodeError"**
```bash
Solution: Ensure validation.csv is saved with UTF-8 encoding
In most editors: Save As → Encoding → UTF-8
```

**4. Questions not displaying properly**
```bash
Solution: Verify validation.csv has all 10 required columns
Check that column 6 (correct answer) contains values 0-3
```

## 📝 Code Examples

### Creating a Custom Question Set

```python
# In manager.py - modify the questions() function
def questions():
    # ... existing code ...
    
    # Filter questions by difficulty
    filtered_questions = [q for q in lst if q[7] == "Medium"]
    
    # Or filter by category
    category_questions = [q for q in lst if q[8] == "Cardiology"]
    
    # Use filtered list instead of full list
    dataset_len = len(filtered_questions)
    # ... rest of code ...
```

### Adding Custom Themes

```python
# In main application
ctk.set_appearance_mode("dark")  # or "light", "system"
ctk.set_default_color_theme("blue")  # or "green", "dark-blue"
```

### Export Leaderboard to PDF/Excel

```python
import pandas as pd

def export_leaderboard(self):
    df = pd.DataFrame(self.get_leaderboard(limit=100))
    df.to_excel('leaderboard.xlsx', index=False)
    # or
    df.to_csv('leaderboard_export.csv', index=False)
```

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

### Development Setup

1. Fork the repository
2. Create your feature branch: `git checkout -b feature/AmazingFeature`
3. Commit your changes: `git commit -m 'Add some AmazingFeature'`
4. Push to the branch: `git push origin feature/AmazingFeature`
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 👥 Authors

- Your Name - Initial work

## 🙏 Acknowledgments

- CustomTkinter library for the modern UI framework
- Python CSV module for data handling
- The medical community for question validation

## 📞 Support

For support, email support@BlazeQuiz.com or open an issue in the GitHub repository.

---

**Made with ❤️ for medical education**