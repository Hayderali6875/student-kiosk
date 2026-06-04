import streamlit as st
import sqlite3
import pandas as pd

st.set_page_config(page_title="Campus Kiosk", layout="wide", initial_sidebar_state="expanded")

st.markdown("""
    <style>
    .announcement-card {
        background-color: #ffffff !important;
        padding: 20px;
        border-radius: 10px;
        border-left: 5px solid #0d6efd !important;
        margin-bottom: 15px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    .announcement-card h3 {
        color: #111111 !important;
        margin-top: 0px !important;
        font-weight: bold !important;
    }
    .announcement-card p {
        color: #222222 !important;
    }
    .faculty-card {
        background-color: #ffffff !important;
        padding: 15px;
        border-radius: 8px;
        border: 1px solid #dee2e6 !important;
        margin-bottom: 10px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.05);
    }
    .faculty-card h4 {
        color: #0d6efd !important;
        margin: 0px 0px 5px 0px !important;
        font-weight: bold !important;
    }
    .faculty-card p {
        color: #333333 !important;
        margin: 5px 0px !important;
    }
    .faculty-span-loc {
        background-color: #e9ecef !important;
        color: #495057 !important;
        padding: 3px 8px;
        border-radius: 4px;
        font-size: 0.85rem;
        margin-right: 10px;
        display: inline-block;
    }
    .faculty-span-mail {
        background-color: #e2f0fe !important;
        color: #0d6efd !important;
        padding: 3px 8px;
        border-radius: 4px;
        font-size: 0.85rem;
        display: inline-block;
    }
    .timetable-row {
        background-color: #ffffff !important;
        padding: 15px 20px;
        border-radius: 8px;
        margin-bottom: 12px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.05);
        border-left: 5px solid #2bc48a !important;
    }
    .timetable-header-label {
        font-size: 0.85rem;
        text-transform: uppercase;
        letter-spacing: 0.5px;
        color: #6c757d;
        margin-bottom: 2px;
        font-weight: bold;
    }
    .timetable-value-text {
        font-size: 1.1rem;
        color: #111111 !important;
        font-weight: 600;
        white-space: normal;
        word-wrap: break-word;
    }
    </style>
""", unsafe_allow_html=True)

def get_data(query, params=()):
    conn = sqlite3.connect('kiosk.db')
    df = pd.read_sql_query(query, conn, params=params)
    conn.close()
    return df

st.sidebar.markdown("# 🏛️ Campus Kiosk")
st.sidebar.markdown("---")

st.sidebar.markdown("### 🔒 System Access")
is_admin = st.sidebar.checkbox("Toggle Admin Login")

if is_admin:
    password = st.sidebar.text_input("Enter Admin Password:", type="password")
    if password == "admin123":
        st.sidebar.success("Access Granted!")
        menu = st.sidebar.radio("Select View:", ["⚙️ Admin Panel"])
    else:
        if password != "":
            st.sidebar.error("Incorrect Password")
        menu = st.sidebar.radio("Select View:", ["📢 Announcements", "📅 Class Timetables", "👤 Faculty Directory", "🗺️ Campus Map"])
else:
    menu = st.sidebar.radio("Touch Screen to Select:", ["📢 Announcements", "📅 Class Timetables", "👤 Faculty Directory", "🗺️ Campus Map"])

if menu != "⚙️ Admin Panel":
    st.toast("Welcome to the Campus Kiosk! Touch the sidebar to navigate.", icon="👋")

if menu == "📢 Announcements":
    st.markdown("# 📢 Campus Announcements")
    st.markdown("Stay updated with the latest news and emergency alerts around the campus.")
    st.write("---")
    
    st.error("⚠️ **EMERGENCY NOTICE:** Final Exam Registrations close this week. Ensure all slots are locked in via the student portal.")
    st.write("")

    df = get_data("SELECT title, content, date_posted FROM Announcements ORDER BY date_posted DESC")
    for index, row in df.iterrows():
        st.markdown(f"""
        <div class="announcement-card">
            <h3>📌 {row['title']}</h3>
            <p style='color: #6c757d !important; font-size: 0.85rem; margin-bottom: 10px;'>Published on: {row['date_posted']}</p>
            <p style='font-size: 1.05rem; margin-bottom: 0px;'>{row['content']}</p>
        </div>
        """, unsafe_allow_html=True)

elif menu == "📅 Class Timetables":
    st.markdown("# 📅 Class Timetables")
    st.markdown("Select your department and year of study to view your current daily lecture schedule.")
    st.write("---")
    
    col1, col2 = st.columns([1, 2])
    with col1:
        st.markdown("### 🔍 Filter Schedule")
        dept = st.selectbox("Select Department:", ["Computer Science", "Cybernetics"])
        year = st.slider("Select Year of Study:", 1, 4, 1)
        st.info("💡 Kiosk Tip: Schedules refresh instantly upon sliding.")
        
    with col2:
        st.markdown(f"### 📋 Schedule Matrix: {dept} (Year {year})")
        df = get_data("SELECT subject, time_slot, room FROM Schedules WHERE department=? AND year_of_study=?", (dept, year))
        if not df.empty:
            for index, row in df.iterrows():
                st.markdown(f"""
                <div class="timetable-row">
                    <div style="display: flex; flex-direction: row; justify-content: space-between; flex-wrap: wrap; gap: 15px;">
                        <div style="flex: 2; min-width: 150px;">
                            <div class="timetable-header-label">📚 Course Module</div>
                            <div class="timetable-value-text">{row['subject']}</div>
                        </div>
                        <div style="flex: 2; min-width: 150px;">
                            <div class="timetable-header-label">⏳ Timeline</div>
                            <div class="timetable-value-text">{row['time_slot']}</div>
                        </div>
                        <div style="flex: 1; min-width: 90px;">
                            <div class="timetable-header-label">📍 Hall</div>
                            <div class="timetable-value-text">{row['room']}</div>
                        </div>
                    </div>
                </div>
                """, unsafe_allow_html=True)
        else:
            st.info("No classes scheduled for this specific combination today.")

elif menu == "👤 Faculty Directory":
    st.markdown("# 👤 Faculty Directory")
    st.markdown("Search for university staff members, direct communication emails, and physical office rooms.")
    st.write("---")
    
    search = st.text_input("🔍 Type professor name or department to filter live directory:")
    df = get_data("SELECT name, department, office_room, email FROM Faculty_Directory WHERE name LIKE ? OR department LIKE ?", (f'%{search}%', f'%{search}%'))
    
    if not df.empty:
        for index, row in df.iterrows():
            st.markdown(f"""
            <div class="faculty-card">
                <h4>👨‍🏫 {row['name']}</h4>
                <p><b>Division:</b> {row['department']}</p>
                <div style='margin-top: 8px;'>
                    <span class="faculty-span-loc">📍 {row['office_room']}</span>
                    <span class="faculty-span-mail">✉️ {row['email']}</span>
                </div>
            </div>
            """, unsafe_allow_html=True)
    else:
        st.warning("No staff members match your current query details.")

elif menu == "🗺️ Campus Map":
    st.markdown("# 🗺️ Campus Floor Navigation")
    st.markdown("Select a level layout below to find classrooms, emergency exits, and facility services.")
    st.write("---")
    
    floor = st.segmented_control("Select Building Floor Layer:", ["Ground Floor", "1st Floor", "2nd Floor", "Engineering Labs"], default="Ground Floor")
    st.write("")
    
    map_images = {
        "Ground Floor": "https://images.unsplash.com/photo-1718819991438-897d9cdf2541?q=80&w=1174&auto=format&fit=crop&ixlib=rb-4.1.0&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D",
        "1st Floor": "https://images.unsplash.com/photo-1524995997946-a1c2e315a42f?auto=format&fit=crop&q=80&w=1200",
        "2nd Floor": "https://images.unsplash.com/photo-1507842217343-583bb7270b66?auto=format&fit=crop&q=80&w=1200",
        "Engineering Labs": "https://images.unsplash.com/photo-1581091226825-a6a2a5aee158?auto=format&fit=crop&q=80&w=1200"
    }
    
    st.image(map_images[floor], caption=f"📍 Official Blueprint Map View: {floor}", use_container_width=True)

elif menu == "⚙️ Admin Panel":
    st.markdown("# 🛠️ Admin Control Dashboard")
    st.write("---")
    
    st.markdown("### 📊 Live System Infrastructure Metrics")
    m_col1, m_col2, m_col3 = st.columns(3)
    
    ann_count = get_data("SELECT COUNT(*) as count FROM Announcements")['count'][0]
    sch_count = get_data("SELECT COUNT(*) as count FROM Schedules")['count'][0]
    fac_count = get_data("SELECT COUNT(*) as count FROM Faculty_Directory")['count'][0]
    
    m_col1.metric("Broadcasted Notices", f"{ann_count} Entries", "Active")
    m_col2.metric("Database Course Routes", f"{sch_count} Records", "Synchronized")
    m_col3.metric("Registered Staff Profiles", f"{fac_count} Faculty", "Verified")
    st.write("---")
    
    admin_tab1, admin_tab2, admin_tab3 = st.tabs([
        "📢 Post New Notice", 
        "📅 Insert Schedule Row", 
        "👤 Register Faculty Profile"
    ])
    
    with admin_tab1:
        title = st.text_input("Announcement Title")
        content = st.text_area("Content")
        if st.button("Publish Announcement"):
            if title and content:
                conn = sqlite3.connect('kiosk.db')
                cursor = conn.cursor()
                cursor.execute("INSERT INTO Announcements (title, content, date_posted) VALUES (?, ?, date('now'))", (title, content))
                conn.commit()
                conn.close()
                st.success("Successfully posted announcement!")
                st.rerun()
            else:
                st.error("Fields cannot be left blank.")
                
    with admin_tab2:
        sched_dept = st.selectbox("Department Target:", ["Computer Science", "Cybernetics"])
        sched_year = st.selectbox("Academic Student Year:", [1, 2, 3, 4])
        sched_subject = st.text_input("Course Module Title")
        sched_time = st.text_input("Assigned Time Window (e.g., Friday 09:00 - 11:00)")
        sched_room = st.text_input("Lecture Hall Designation")
        
        if st.button("Save Schedule Slot"):
            if sched_subject and sched_time and sched_room:
                conn = sqlite3.connect('kiosk.db')
                cursor = conn.cursor()
                cursor.execute("INSERT INTO Schedules (department, year_of_study, subject, time_slot, room) VALUES (?, ?, ?, ?, ?)", 
                               (sched_dept, sched_year, sched_subject, sched_time, sched_room))
                conn.commit()
                conn.close()
                st.success("Successfully written timetable matrix record!")
                st.rerun()
            else:
                st.error("Fields cannot be left blank.")

    with admin_tab3:
        fac_name = st.text_input("Faculty Academic Full Name")
        fac_dept = st.selectbox("Staff Department Assignment:", ["Computer Science", "Cybernetics"])
        fac_office = st.text_input("Office Identifier Tag")
        fac_email = st.text_input("Verified Email Address")
        
        if st.button("Register Staff Profile"):
            if fac_name and fac_office and fac_email:
                conn = sqlite3.connect('kiosk.db')
                cursor = conn.cursor()
                cursor.execute("INSERT INTO Faculty_Directory (name, department, office_room, email) VALUES (?, ?, ?, ?)", 
                               (fac_name, fac_dept, fac_office, fac_email))
                conn.commit()
                conn.close()
                st.success("Successfully added employee profile record!")
                st.rerun()
            else:
                st.error("Fields cannot be left blank.")