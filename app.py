import streamlit as st
import datetime
from datetime import date, timedelta
import pandas as pd
import time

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
    .main {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    }
    .streak-card {
        background: linear-gradient(135deg, #ff6b6b 0%, #ee5a24 100%);
        color: white;
        padding: 20px;
        border-radius: 15px;
        text-align: center;
        margin-bottom: 20px;
    }
    .stat-card {
        background: white;
        padding: 20px;
        border-radius: 15px;
        text-align: center;
        box-shadow: 0 2px 10px rgba(0,0,0,0.1);
    }
    </style>
""", unsafe_allow_html=True)

# Initialize session state
if 'current_section' not in st.session_state:
    st.session_state.current_section = 'Dashboard'

if 'streak' not in st.session_state:
    st.session_state.streak = 3

if 'timer_running' not in st.session_state:
    st.session_state.timer_running = False

if 'timer_time' not in st.session_state:
    st.session_state.timer_time = 25 * 60  # 25 minutes in seconds

if 'last_timer_update' not in st.session_state:
    st.session_state.last_timer_update = time.time()

# Sample data
upcoming_deadlines = [
    {"subject": "System Fundamentals", "due_date": "Oct 5, 2025", "badge": "Tomorrow"},
    {"subject": "Application Devt.", "due_date": "Oct 6, 2025", "badge": "2 days"},
    {"subject": "Rizal", "due_date": "Oct 4, 2025", "badge": "Today"}
]

study_history = [
    {"date": "Sept 29", "subject": "System Fundamentals", "hours": 4},
    {"date": "Oct 2", "subject": "Application Devt.", "hours": 7},
    {"date": "Oct 1", "subject": "Rizal", "hours": 2}
]

weekly_hours = {
    "Mon": 4, "Tue": 5, "Wed": 6, "Thu": 7, "Fri": 8, "Sat": 9, "Sun": 10
}

today_schedule = [
    {"time": "10:00 AM", "task": "System Fundamentals"},
    {"time": "01:00 PM", "task": "Application Making"},
    {"time": "07:00 PM", "task": "Rizal History"},
    {"time": "09:00 PM", "task": "Review & Planning"}
]

motivational_quotes = [
    "Believe in yourself! You are capable of amazing things when you put your mind to it.",
    "Every small step forward is progress worth celebrating.",
    "Success is not final, failure is not fatal: it is the courage to continue that counts.",
    "The only way to do great work is to love what you do.",
    "You don't have to be great to start, but you have to start to be great."
]

# Sidebar
with st.sidebar:
    st.markdown("## 📊 Task Tackler")
    st.markdown("---")
    
    # Streak Card
    st.markdown(f"""
        <div class="streak-card">
            <div style="font-size: 14px; opacity: 0.9; margin-bottom: 5px;">Current Streak</div>
            <div style="font-size: 32px; font-weight: 700; margin-bottom: 10px;">{st.session_state.streak} Days</div>
            <div style="font-size: 24px;">🔥</div>
        </div>
    """, unsafe_allow_html=True)
    
    st.markdown("### Main Menu")
    
    # Navigation
    if st.button("📊 Dashboard", use_container_width=True):
        st.session_state.current_section = 'Dashboard'
        st.rerun()
    
    if st.button("📅 AI Smart Calendar", use_container_width=True):
        st.session_state.current_section = 'Calendar'
        st.rerun()
    
    if st.button("⏱️ Focus Timer", use_container_width=True):
        st.session_state.current_section = 'Timer'
        st.rerun()
    
    if st.button("💪 Motivation Zone", use_container_width=True):
        st.session_state.current_section = 'Motivation'
        st.rerun()

# Main content based on current section
if st.session_state.current_section == 'Dashboard':
    st.title("Dashboard")
    st.markdown("---")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.subheader("📅 Upcoming Deadlines")
        for deadline in upcoming_deadlines:
            with st.container():
                col_a, col_b, col_c = st.columns([3, 2, 1])
                with col_a:
                    st.write(f"**{deadline['subject']}**")
                    st.write(f"Due: {deadline['due_date']}")
                with col_b:
                    if deadline['badge'] == 'Today':
                        st.markdown(f"<span style='background: #ff6b6b; color: white; padding: 4px 12px; border-radius: 20px; font-size: 12px; font-weight: 600;'>{deadline['badge']}</span>", unsafe_allow_html=True)
                    elif deadline['badge'] == 'Tomorrow':
                        st.markdown(f"<span style='background: #ffa500; color: white; padding: 4px 12px; border-radius: 20px; font-size: 12px; font-weight: 600;'>{deadline['badge']}</span>", unsafe_allow_html=True)
                    else:
                        st.markdown(f"<span style='background: #ffd700; color: white; padding: 4px 12px; border-radius: 20px; font-size: 12px; font-weight: 600;'>{deadline['badge']}</span>", unsafe_allow_html=True)
        
        st.markdown("---")
        st.subheader("📚 Study History")
        
        df = pd.DataFrame(study_history)
        st.dataframe(
            df,
            column_config={
                "hours": st.column_config.ProgressColumn(
                    "Hours",
                    min_value=0,
                    max_value=10,
                    format="%dh"
                )
            },
            hide_index=True,
            use_container_width=True
        )
    
    with col2:
        st.subheader("📊 Weekly Study Hours")
        
        # Weekly hours visualization
        week_data = pd.DataFrame(list(weekly_hours.items()), columns=['Day', 'Hours'])
        st.bar_chart(week_data.set_index('Day'), use_container_width=True)
        
        st.markdown("---")
        st.subheader("📅 AI Smart Calendar")
        
        # Get current month
        today = date.today()
        current_month = today.month
        current_year = today.year
        
        st.calendar_input("Calendar", default_value=today)

elif st.session_state.current_section == 'Calendar':
    st.title("AI Smart Calendar")
    st.markdown("---")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.subheader("📅 Calendar View")
        
        # Calendar input
        selected_date = st.date_input(
            "Select Date",
            value=date.today(),
            label_visibility="collapsed"
        )
        
        st.write(f"Selected Date: {selected_date.strftime('%B %d, %Y')}")
    
    with col2:
        st.subheader("📋 Today's Schedule")
        
        for schedule in today_schedule:
            st.write(f"**{schedule['time']}**")
            st.write(f"{schedule['task']}")
            st.markdown("---")

elif st.session_state.current_section == 'Timer':
    st.title("⏱️ Focus Timer")
    st.markdown("---")
    
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        st.markdown("""
            <div style="text-align: center; color: #6c757d; font-style: italic; margin-bottom: 30px;">
                Focus now, succeed later!
            </div>
        """, unsafe_allow_html=True)
        
        # Timer display
        minutes = st.session_state.timer_time // 60
        seconds = st.session_state.timer_time % 60
        timer_display = f"{minutes:02d}:{seconds:02d}"
        
        st.markdown(f"""
            <div style="font-size: 72px; font-weight: 700; text-align: center; margin: 30px 0; font-family: 'Courier New', monospace;">
                {timer_display}
            </div>
        """, unsafe_allow_html=True)
        
        # Timer controls
        col_btn1, col_btn2, col_btn3 = st.columns(3)
        
        with col_btn1:
            if st.button("▶️ Start", use_container_width=True, type="primary"):
                if not st.session_state.timer_running:
                    st.session_state.timer_running = True
                    st.session_state.last_timer_update = time.time()
                    st.rerun()
        
        with col_btn2:
            if st.button("⏸️ Pause", use_container_width=True):
                if st.session_state.timer_running:
                    st.session_state.timer_running = False
                    st.rerun()
        
        with col_btn3:
            if st.button("🔄 Reset", use_container_width=True):
                st.session_state.timer_time = 25 * 60
                st.session_state.timer_running = False
                st.rerun()
        
        # Timer logic
        if st.session_state.timer_running:
            current_time = time.time()
            elapsed = current_time - st.session_state.last_timer_update
            
            if elapsed >= 1:
                if st.session_state.timer_time > 0:
                    st.session_state.timer_time -= int(elapsed)
                    st.session_state.last_timer_update = current_time
                    time.sleep(0.1)
                    st.rerun()
                else:
                    st.session_state.timer_running = False
                    st.balloons()
                    st.success("🎉 Focus session completed!")

elif st.session_state.current_section == 'Motivation':
    st.title("💪 Motivation Zone")
    st.markdown("---")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("""
            <div style="background: #f8f9fa; padding: 30px; border-radius: 15px; border-left: 5px solid #667eea; margin-bottom: 30px;">
                <div style="font-size: 20px; font-style: italic; color: #495057; line-height: 1.6; margin-bottom: 15px;">
                    "{motivational_quotes[st.session_state.streak % len(motivational_quotes)]}"
                </div>
                <div style="font-weight: 600; color: #667eea;">Daily Quote of the Day</div>
            </div>
        """.format(motivational_quotes[st.session_state.streak % len(motivational_quotes)]), unsafe_allow_html=True)
        
        st.markdown(f"""
            <div style="background: linear-gradient(135deg, #ff6b6b 0%, #ee5a24 100%); color: white; padding: 25px; border-radius: 15px; margin-bottom: 30px;">
                <div style="font-size: 24px; font-weight: 700; margin-bottom: 10px;">Day {st.session_state.streak} Streak - Keep going! 🔥</div>
                <div>You're building amazing habits!</div>
            </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.subheader("📊 Your Stats")
        
        stats = [
            ("Tasks Completed", 2),
            ("Total Study Time", 9),
            ("Focus Rate", "87%"),
            ("Goals Achieved", 12)
        ]
        
        for label, value in stats:
            st.markdown(f"""
                <div class="stat-card">
                    <div style="font-size: 32px; font-weight: 700; color: #667eea; margin-bottom: 10px;">{value}</div>
                    <div style="font-size: 14px; color: #6c757d; font-weight: 600;">{label}</div>
                </div>
            """, unsafe_allow_html=True)
            st.markdown("---")
