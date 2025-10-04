import streamlit as st
import pandas as pd
import datetime
import time
from streamlit_option_menu import option_menu
import plotly.express as px
import plotly.graph_objects as go

# Page configuration
st.set_page_config(
    page_title="Task Tackler",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1rem;
        border-radius: 10px;
        margin-bottom: 2rem;
        color: white;
    }
    
    .streak-card {
        background: linear-gradient(135deg, #ff6b6b 0%, #ee5a24 100%);
        color: white;
        padding: 1.5rem;
        border-radius: 15px;
        text-align: center;
        margin: 1rem 0;
    }
    
    .stat-card {
        background: white;
        padding: 1.5rem;
        border-radius: 15px;
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
        text-align: center;
        margin: 0.5rem 0;
    }
    
    .deadline-item {
        background: white;
        padding: 1rem;
        border-radius: 10px;
        margin: 0.5rem 0;
        box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        display: flex;
        justify-content: space-between;
        align-items: center;
    }
    
    .timer-display {
        font-size: 4rem;
        font-weight: bold;
        text-align: center;
        color: #333;
        font-family: 'Courier New', monospace;
        margin: 2rem 0;
    }
    
    .quote-card {
        background: #f8f9fa;
        padding: 2rem;
        border-radius: 15px;
        border-left: 5px solid #667eea;
        margin: 1rem 0;
    }
    
    .motivation-banner {
        background: linear-gradient(135deg, #ff6b6b 0%, #ee5a24 100%);
        color: white;
        padding: 1.5rem;
        border-radius: 15px;
        text-align: center;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'current_streak' not in st.session_state:
    st.session_state.current_streak = 3

if 'timer_running' not in st.session_state:
    st.session_state.timer_running = False

if 'timer_time' not in st.session_state:
    st.session_state.timer_time = 25 * 60  # 25 minutes in seconds

if 'timer_start_time' not in st.session_state:
    st.session_state.timer_start_time = None

# Sidebar
with st.sidebar:
    st.markdown("""
    <div style="text-align: center; margin-bottom: 2rem;">
        <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                    color: white; 
                    width: 50px; 
                    height: 50px; 
                    border-radius: 10px; 
                    display: inline-flex; 
                    align-items: center; 
                    justify-content: center; 
                    font-weight: bold; 
                    font-size: 18px; 
                    margin-bottom: 1rem;">
            TT
        </div>
        <h2 style="color: #333; margin: 0;">Task Tackler</h2>
    </div>
    """, unsafe_allow_html=True)
    
    # Streak Card
    st.markdown(f"""
    <div class="streak-card">
        <div style="font-size: 14px; opacity: 0.9; margin-bottom: 5px;">Current Streak</div>
        <div style="font-size: 32px; font-weight: 700; margin-bottom: 10px;">{st.session_state.current_streak} Days</div>
        <div style="font-size: 24px;">🔥</div>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("### MAIN MENU")
    
    # Navigation
    selected = option_menu(
        menu_title=None,
        options=["Dashboard", "AI Smart Calendar", "Focus Timer", "Motivation Zone"],
        icons=["bar-chart", "calendar", "stopwatch", "lightning"],
        menu_icon="cast",
        default_index=0,
        styles={
            "container": {"padding": "0!important", "background-color": "#fafafa"},
            "icon": {"color": "#667eea", "font-size": "20px"},
            "nav-link": {
                "font-size": "16px",
                "text-align": "left",
                "margin": "0px",
                "--hover-color": "#eee",
            },
            "nav-link-selected": {"background-color": "#667eea"},
        }
    )

# Main content area
st.markdown(f"""
<div class="main-header">
    <div style="display: flex; justify-content: space-between; align-items: center;">
        <h1 style="margin: 0; font-size: 28px;">{selected}</h1>
        <div style="display: flex; align-items: center; gap: 10px;">
            <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                        color: white; 
                        width: 35px; 
                        height: 35px; 
                        border-radius: 50%; 
                        display: flex; 
                        align-items: center; 
                        justify-content: center; 
                        font-weight: bold; 
                        font-size: 14px;">
                JS
            </div>
            <span style="font-weight: 600;">Jastine Mae Siega</span>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# Dashboard Page
if selected == "Dashboard":
    col1, col2 = st.columns([2, 1])
    
    with col1:
        # Upcoming Deadlines
        st.markdown("### 📅 Upcoming Deadlines")
        deadlines = [
            {"subject": "System Fundamentals", "date": "Oct 5, 2025", "badge": "Tomorrow", "color": "#ff6b6b"},
            {"subject": "Application Devt.", "date": "Oct 6, 2025", "badge": "2 days", "color": "#ff6b6b"},
            {"subject": "Rizal", "date": "Oct 4, 2025", "badge": "Today", "color": "#ff6b6b"}
        ]
        
        for deadline in deadlines:
            st.markdown(f"""
            <div class="deadline-item">
                <div>
                    <div style="font-weight: 600; color: #333; font-size: 16px;">{deadline['subject']}</div>
                    <div style="font-size: 14px; color: #6c757d;">Due: {deadline['date']}</div>
                </div>
                <span style="background: {deadline['color']}; color: white; padding: 4px 12px; border-radius: 20px; font-size: 12px; font-weight: 600;">
                    {deadline['badge']}
                </span>
            </div>
            """, unsafe_allow_html=True)
        
        # Study History
        st.markdown("### 📚 Study History")
        study_data = {
            'Date': ['Sept 29', 'Oct 2', 'Oct 1'],
            'Subject': ['System Fundamentals', 'Application Devt.', 'Rizal'],
            'Hours': ['4h', '7h', '2h']
        }
        df_study = pd.DataFrame(study_data)
        st.dataframe(df_study, use_container_width=True, hide_index=True)
    
    with col2:
        # Weekly Study Hours
        st.markdown("### 📊 Weekly Study Hours")
        week_data = {
            'Day': ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'],
            'Hours': [4, 5, 6, 7, 8, 9, 10]
        }
        df_week = pd.DataFrame(week_data)
        
        fig = px.bar(df_week, x='Day', y='Hours', 
                    title="", 
                    color='Hours',
                    color_continuous_scale='Blues')
        fig.update_layout(showlegend=False, height=300)
        st.plotly_chart(fig, use_container_width=True)
        
        # AI Smart Calendar (Mini)
        st.markdown("### 🤖 AI Smart Calendar")
        current_date = datetime.date.today()
        st.markdown(f"**{current_date.strftime('%B %Y')}**")
        
        # Simple calendar display
        cal_data = []
        for i in range(1, 32):
            if i <= 31:  # October has 31 days
                cal_data.append(i)
            else:
                cal_data.append("")
        
        # Create a simple grid
        cols = st.columns(7)
        days = ['S', 'M', 'T', 'W', 'T', 'F', 'S']
        for i, day in enumerate(days):
            cols[i].write(f"**{day}**")
        
        # Display calendar days
        for week in range(5):
            cols = st.columns(7)
            for day in range(7):
                day_num = week * 7 + day + 1
                if day_num <= 31:
                    if day_num == 4:  # Highlight today
                        cols[day].markdown(f"<div style='background: #667eea; color: white; padding: 10px; border-radius: 8px; text-align: center; font-weight: bold;'>{day_num}</div>", unsafe_allow_html=True)
                    else:
                        cols[day].write(f"{day_num}")

# AI Smart Calendar Page
elif selected == "AI Smart Calendar":
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("### 📅 AI Smart Calendar")
        current_date = datetime.date.today()
        st.markdown(f"**{current_date.strftime('%B %Y')}**")
        
        # Calendar navigation
        col_prev, col_next = st.columns([1, 1])
        with col_prev:
            if st.button("‹ Previous"):
                pass  # Add month navigation logic
        with col_next:
            if st.button("Next ›"):
                pass  # Add month navigation logic
        
        # Calendar grid
        cols = st.columns(7)
        days = ['S', 'M', 'T', 'W', 'T', 'F', 'S']
        for i, day in enumerate(days):
            cols[i].write(f"**{day}**")
        
        # Display calendar days
        for week in range(5):
            cols = st.columns(7)
            for day in range(7):
                day_num = week * 7 + day + 1
                if day_num <= 31:
                    if day_num == 4:  # Highlight today
                        cols[day].markdown(f"<div style='background: #667eea; color: white; padding: 10px; border-radius: 8px; text-align: center; font-weight: bold;'>{day_num}</div>", unsafe_allow_html=True)
                    else:
                        cols[day].write(f"{day_num}")
    
    with col2:
        st.markdown("### 📋 Today's Schedule")
        schedule = [
            {"time": "10:00 AM", "task": "System Fundamentals"},
            {"time": "01:00 PM", "task": "Application Making"},
            {"time": "07:00 PM", "task": "Rizal History"},
            {"time": "09:00 PM", "task": "Review & Planning"}
        ]
        
        for item in schedule:
            st.markdown(f"""
            <div style="display: flex; align-items: center; gap: 15px; padding: 12px 0; border-bottom: 1px solid #e9ecef;">
                <div style="font-weight: 600; color: #333; min-width: 80px; font-size: 14px;">{item['time']}</div>
                <div style="color: #495057; font-size: 14px;">{item['task']}</div>
            </div>
            """, unsafe_allow_html=True)

# Focus Timer Page
elif selected == "Focus Timer":
    st.markdown("### ⏱️ Focus Timer")
    st.markdown('<div style="text-align: center; font-size: 18px; color: #6c757d; margin-bottom: 30px; font-style: italic;">Focus now, succeed later!</div>', unsafe_allow_html=True)
    
    # Timer display
    minutes = st.session_state.timer_time // 60
    seconds = st.session_state.timer_time % 60
    timer_display = f"{minutes:02d}:{seconds:02d}"
    
    st.markdown(f'<div class="timer-display">{timer_display}</div>', unsafe_allow_html=True)
    
    # Timer controls
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("Start", key="start_timer", type="primary"):
            st.session_state.timer_running = True
            st.session_state.timer_start_time = time.time()
            st.rerun()
    
    with col2:
        if st.button("Pause", key="pause_timer"):
            st.session_state.timer_running = False
            st.rerun()
    
    with col3:
        if st.button("Reset", key="reset_timer"):
            st.session_state.timer_running = False
            st.session_state.timer_time = 25 * 60
            st.rerun()
    
    # Timer logic
    if st.session_state.timer_running:
        if st.session_state.timer_time > 0:
            time.sleep(1)
            st.session_state.timer_time -= 1
            st.rerun()
        else:
            st.session_state.timer_running = False
            st.success("Focus session completed! 🎉")

# Motivation Zone Page
elif selected == "Motivation Zone":
    st.markdown("### 💪 Motivation Zone")
    
    # Daily Quote
    st.markdown("""
    <div class="quote-card">
        <div style="font-size: 20px; font-style: italic; color: #495057; line-height: 1.6; margin-bottom: 15px;">
            "Believe in yourself! You are capable of amazing things when you put your mind to it. Every small step forward is progress worth celebrating."
        </div>
        <div style="font-weight: 600; color: #667eea;">Daily Quote of the Day</div>
    </div>
    """, unsafe_allow_html=True)
    
    # Streak Motivation
    st.markdown(f"""
    <div class="motivation-banner">
        <div style="font-size: 24px; font-weight: 700; margin-bottom: 10px;">Day {st.session_state.current_streak} Streak - Keep going! 🔥</div>
        <div>You're building amazing habits!</div>
    </div>
    """, unsafe_allow_html=True)
    
    # Statistics Grid
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="stat-card">
            <div style="font-size: 32px; font-weight: 700; color: #667eea; margin-bottom: 10px;">2</div>
            <div style="font-size: 14px; color: #6c757d; font-weight: 600;">Tasks Completed</div>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="stat-card">
            <div style="font-size: 32px; font-weight: 700; color: #667eea; margin-bottom: 10px;">87%</div>
            <div style="font-size: 14px; color: #6c757d; font-weight: 600;">Focus Rate</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="stat-card">
            <div style="font-size: 32px; font-weight: 700; color: #667eea; margin-bottom: 10px;">9</div>
            <div style="font-size: 14px; color: #6c757d; font-weight: 600;">Total Study Time</div>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="stat-card">
            <div style="font-size: 32px; font-weight: 700; color: #667eea; margin-bottom: 10px;">12</div>
            <div style="font-size: 14px; color: #6c757d; font-weight: 600;">Goals Achieved</div>
        </div>
        """, unsafe_allow_html=True)
