# Task Tackler - Streamlit Version

A modern task management and productivity application built with Streamlit, replicating the original HTML interface.

## Features

- **Dashboard**: Overview of upcoming deadlines, study history, and weekly study hours
- **AI Smart Calendar**: Interactive calendar with today's schedule
- **Focus Timer**: Pomodoro-style timer for focused work sessions
- **Motivation Zone**: Daily quotes, streak tracking, and achievement statistics

## Installation

1. Install the required dependencies:
```bash
pip install -r requirements.txt
```

2. Run the Streamlit application:
```bash
streamlit run app.py
```

3. Open your browser and navigate to `http://localhost:8501`

## Usage

- Use the sidebar navigation to switch between different sections
- The Focus Timer includes Start, Pause, and Reset functionality
- All data is currently static for demonstration purposes
- The interface closely matches the original HTML design

## Dependencies

- streamlit
- pandas
- plotly
- streamlit-option-menu

## Customization

You can modify the data in the `app.py` file to customize:
- Upcoming deadlines
- Study history
- Weekly study hours
- Today's schedule
- Daily quotes
- Statistics and achievements
