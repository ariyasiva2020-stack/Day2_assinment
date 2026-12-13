
import streamlit as st


# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Student Grade Manager",
    page_icon="🎓",
    layout="wide"
)


# ==========================================
# 2. GRADE CALCULATION
# ==========================================

def get_grade(mark):

    if mark >= 90:
        return "A"

    elif mark >= 80:
        return "B"

    elif mark >= 70:
        return "C"

    elif mark >= 60:
        return "D"

    else:
        return "E"


# ==========================================
# 3. SESSION STATE
# ==========================================

if "students" not in st.session_state:
    st.session_state.students = []


# ==========================================
# 4. APPLICATION HEADER
# ==========================================

st.title("🎓 Student Grade Manager")
st.caption("Student Marks Management & Grade Analysis")

st.divider()


# ==========================================
# 5. TWO COLUMN LAYOUT
# ==========================================

left_col, right_col = st.columns(
    [1, 2],
    gap="large"
)


# ==========================================
# LEFT SIDE - STUDENT ENTRY
# ==========================================

with left_col:

    st.subheader("📝 Add New Student")

    with st.form(
        "student_entry_form",
        clear_on_submit=True
    ):

        name = st.text_input(
            "Student Name",
            placeholder="Enter student name"
        )

        mark = st.number_input(
            "Student Mark",
            min_value=0,
            max_value=100,
            value=0,
            step=1
        )

        submitted = st.form_submit_button(
            "➕ Add Student",
            type="primary",
            width="stretch"
        )


    # Process form submission

    if submitted:

        clean_name = name.strip()

        if clean_name == "":

            st.error("Please enter student name!")

        else:

            student = {
                "name": clean_name,
                "mark": int(mark)
            }

            st.session_state.students.append(student)

            st.success(
                f"{clean_name} added successfully!"
            )


    st.divider()

    st.caption("Enter student details and click Add Student.")


# ==========================================
# RIGHT SIDE - RESULTS DASHBOARD
# ==========================================

with right_col:

    st.subheader("📊 Student Results")

    if st.session_state.students:

        # Prepare results with grades

        results = []

        for student in st.session_state.students:

            name = student["name"]
            mark = student["mark"]

            grade = get_grade(mark)

            results.append({
                "Name": name,
                "Mark": mark,
                "Grade": grade
            })


        # Show total student count

        st.caption(
            f"Total Students: {len(st.session_state.students)}"
        )


        # Display student table
        # Fixed height keeps scrolling inside the table

        st.dataframe(
            results,
            width="stretch",
            height=300,
            hide_index=True
        )


        # ======================================
        # CLASS PERFORMANCE
        # ======================================

        marks = [
            student["mark"]
            for student in st.session_state.students
        ]

        average = sum(marks) / len(marks)

        highest = max(marks)

        lowest = min(marks)


        st.subheader("📈 Class Performance")

        metric1, metric2, metric3 = st.columns(3)

        with metric1:

            st.metric(
                "Average",
                f"{average:.1f}"
            )

        with metric2:

            st.metric(
                "Highest",
                highest
            )

        with metric3:

            st.metric(
                "Lowest",
                lowest
            )


    else:

        st.info(
            "No student records yet. Add your first student!"
        )


# ==========================================
# 6. FOOTER
# ==========================================

st.divider()

st.caption(
    "Student Grade Manager | Python + Streamlit"
)

