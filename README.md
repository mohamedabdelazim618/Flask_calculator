# Flask Calculator

A simple web-based calculator application built with Flask. Perform basic arithmetic operations through an intuitive web interface.

## Features

- **Basic Operations**: Add, subtract, multiply, and divide numbers
- **Web Interface**: Clean and user-friendly HTML interface
- **Error Handling**: Validates user input and handles division by zero
- **Responsive Design**: Styled with CSS for better user experience
- **About Page**: Information about the application

## Project Structure

```
Flask_calculator/
├── app.py              # Main Flask application
├── calc.py             # Calculator logic and operations
├── README.md           # This file
├── static/
│   └── style.css       # Stylesheet for the web interface
└── templates/
    ├── calculator.html # Calculator form and results
    └── about.html      # About page
     
```

## Installation

### Prerequisites

- Python 3.6 or higher
- pip (Python package manager)

### Setup

1. Clone or download this repository:
   ```bash
   git clone <repository-url>
   cd Flask_calculator
   ```

2. Create a virtual environment (optional but recommended):
   ```bash
   python -m venv venv
   ```

3. Activate the virtual environment:
   - **Windows**:
     ```bash
     venv\Scripts\activate
     ```
   - **macOS/Linux**:
     ```bash
     source venv/bin/activate
     ```

4. Install Flask:
   ```bash
   pip install flask
   ```

## Usage

1. Start the Flask development server:
   ```bash
   python app.py
   ```

2. Open your web browser and navigate to:
   ```
   http://localhost:5000
   ```

3. Use the calculator:
   - Enter two numbers
   - Select an operation (Add, Subtract, Multiply, Divide)
   - Click the calculate button to see the result

## Routes

- `/` - Home page with a greeting message
- `/calculator` - Main calculator interface (GET/POST)
- `/about` - About page with application information

## Error Handling

- **Invalid Input**: The application validates that inputs are valid numbers
- **Division by Zero**: Prevents division by zero with an appropriate error message
- **General Errors**: Displays user-friendly error messages for any invalid operations

## Technologies Used

- **Flask**: Lightweight Python web framework
- **HTML**: Structure and markup
- **CSS**: Styling and layout
- **Python**: Backend logic

## License

This project is open source and available for personal and educational use.

## Author

Created as a Flask learning project.
