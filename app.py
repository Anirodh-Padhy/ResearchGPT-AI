import streamlit as st
import plotly.express as px

from src.auth import (
    register_user,
    login_user,
    get_pending_users,
    approve_user,
    get_all_users,
    delete_user,
    update_role
)
from manager.paper_manager import (
    save_paper,
    load_papers,
    delete_paper
)

from ai.rag_engine import (
    research_chat
)

from review.chat_memory import (

    save_chat,

    load_chat_history
)

from review.literature_review import (
    generate_literature_review
)

from review.review_manager import (
    save_review
)

from uploads.research_gap import (
    detect_research_gaps
)

from manager.gap_manager import (
    save_gap_analysis,
    load_gap_history
)

from review.review_manager import (
    save_review,
    load_reviews
)

from analytics.analytics import (

    get_paper_analytics,

    get_chat_analytics,

    get_review_count,

    get_gap_count
)

from generator.presentation_generator import (
    generate_presentation
)

from manager.presentation_manager import (
    save_presentation,
    load_presentations
)
from thesis.thesis_generator import (
    generate_thesis
)

from thesis.thesis_manager import (
    save_thesis_document,
    load_thesis_documents
)

from manager.team_manager import (
    create_team,
    get_teams
)

from manager.project_manager import (
    create_project,
    load_projects
)

from analytics.admin_analytics import (
    get_platform_stats
)

st.set_page_config(

    page_title="ResearchGPT AI",

    layout="wide"
)

# =====================================
# SESSION
# =====================================

if "logged_in" not in st.session_state:

    st.session_state.logged_in = False

if "role" not in st.session_state:

    st.session_state.role = ""

if "email" not in st.session_state:
    st.session_state.email = ""

if "username" not in st.session_state:
    st.session_state.username = ""

# =====================================
# AUTH PAGE
# =====================================

if not st.session_state.logged_in:

    st.title(
        "📚 ResearchGPT AI"
    )

    st.subheader(
        "Enterprise Research Assistant Platform"
    )

    auth_mode = st.sidebar.selectbox(

        "Authentication",

        [
            "Login",
            "Register"
        ]
    )

    # --------------------------

    if auth_mode == "Login":

        email = st.text_input(
            "Email"
        )

        password = st.text_input(
            "Password",
            type="password"
        )

        if st.button("Login"):

            success, msg, role = login_user(

                email,

                password
            )

            if success:

                st.session_state.logged_in = True

                st.session_state.role = role

                st.session_state.email = email

                st.session_state.username = email

                st.success(msg)

                st.rerun()

            else:

                st.error(msg)

    # --------------------------

    else:

        username = st.text_input(
            "Username"
        )

        email = st.text_input(
            "Email"
        )

        password = st.text_input(
            "Password",
            type="password"
        )

        role = st.selectbox(

            "Role",

            [
                "student",
                "researcher"
            ]
        )

        if st.button(
            "Register"
        ):

            success, msg = register_user(

                username,

                email,

                password,

                role
            )

            if success:

                st.success(msg)

            else:

                st.error(msg)

# =====================================
# MAIN APP
# =====================================

else:

    if "username" not in st.session_state:
        st.session_state.username = st.session_state.email

    st.sidebar.success(
        f"Logged In As: {st.session_state.email}"
    )

    st.sidebar.info(
        f"Role: {st.session_state.role}"
    )

    if st.sidebar.button("Logout"):

        st.session_state.logged_in = False
        st.session_state.role = ""
        st.session_state.email = ""

        st.rerun()

    # =====================================
    # MENU
    # =====================================

    menu_items = [

        "Dashboard",

        "Research Papers",

        "Research Chat",

        "Multi-Paper Comparison",

        "Literature Review Generator",

        "Research Gap Detector",

        "Gap Analysis History",

        "Presentation Generator",

        "Presentation History",

        "Proposal & Thesis Generator",

        "Thesis History",

        "Chat History",

        "Team Workspace",

        "Analytics Dashboard"
    ]

    if st.session_state.role == "admin":

        menu_items.append(
            "Admin Dashboard"
        )

    menu = st.sidebar.radio(

        "Navigation",

        menu_items
    )

    # =====================================
    # DASHBOARD
    # =====================================

    if menu == "Dashboard":

        st.title(
            "📚 ResearchGPT Dashboard"
        )

        papers = load_papers(
            st.session_state.username
        )

        history = load_chat_history(
            st.session_state.username
        )

        reviews = load_reviews(
            st.session_state.username
        )

        gaps = load_gap_history(
            st.session_state.username
        )

        col1, col2, col3, col4 = st.columns(4)

        with col1:
        
            st.metric(
                "Research Papers",
                len(papers)
            )

        with col2:
        
            st.metric(
                "Research Chats",
                len(history)
            )

        with col3:
        
            st.metric(
                "Literature Reviews",
                len(reviews)
            )

        with col4:
        
            st.metric(
                "Gap Analyses",
                len(gaps)
            )

    # =====================================
    # RESEARCH PAPERS
    # =====================================

    elif menu == "Research Papers":

        st.title(
            "📄 Research Paper Library"
        )

        uploaded_file = st.file_uploader(

            "Upload Research Paper",

            type=["pdf"]
        )

        if uploaded_file:

            if st.button(
                "Save Paper"
            ):

                save_paper(

                    st.session_state.username,

                    uploaded_file
                )

                st.success(
                    "Paper uploaded successfully."
                )

                st.rerun()

        st.markdown("---")

        papers = load_papers(

            st.session_state.username
        )

        if papers:

            for paper in papers:

                paper_id = paper[0]

                filename = paper[1]

                upload_date = paper[3]

                with st.expander(

                    f"{filename} • {upload_date}"
                ):

                    st.write(
                        filename
                    )

                    if st.button(

                        "Delete",

                        key=f"delete_{paper_id}"
                    ):

                        delete_paper(
                            paper_id
                        )

                        st.rerun()

        else:

            st.info(
                "No papers uploaded."
            )

    # =====================================
    # RESEARCH CHAT
    # =====================================

    elif menu == "Research Chat":

        st.title(
            "🧠 Research Paper Chat"
        )

        papers = load_papers(
            st.session_state.username
        )

        if not papers:

            st.warning(
                "Upload papers first."
            )

        else:

            paper_names = [

                paper[1]

                for paper in papers
            ]

            selected_paper = st.selectbox(

                "Select Paper",

                paper_names
            )

            question = st.text_area(

                "Ask Question"
            )

            if st.button(
                "Analyze Paper"
            ):

                if question:

                    from src.database import cursor

                    cursor.execute(

                        """

                        SELECT extracted_text

                        FROM research_papers

                        WHERE filename=?

                        """,

                        (selected_paper,)
                    )

                    result = cursor.fetchone()

                    if result:

                        paper_text = result[0]

                        from uploads.embeddings import (

                            create_vector_store,

                            search_documents
                        )

                        index, chunks = (

                            create_vector_store(
                                paper_text
                            )
                        )

                        retrieved_chunks = (

                            search_documents(

                                question,

                                index,

                                chunks
                            )
                        )

                        context = "\n\n".join(
                            retrieved_chunks
                        )

                        answer = research_chat(

                            context,

                            question
                        )

                        save_chat(
                        
                            st.session_state.username,

                            selected_paper,

                            question,

                            answer
                        )

                        st.subheader(
                            "AI Answer"
                        )

                        st.write(answer)
    # =====================================
    # CHAT HISTORY
    # =====================================

    elif menu == "Chat History":

        st.title(
            "📜 Research Chat History"
        )

        history = load_chat_history(
            st.session_state.username
        )

        if history:

            for chat in history:

                paper_name = chat[2]

                question = chat[3]

                answer = chat[4]

                created_at = chat[5]

                with st.expander(

                    f"{paper_name} • {created_at}"
                ):

                    st.write(
                        f"**Question:** {question}"
                    )

                    st.write(
                        f"**Answer:** {answer}"
                    )

        else:

            st.info(
                "No chat history found."
            )




    # =====================================
    # Multi-Paper Comparison Page
    # =====================================

    elif menu == "Multi-Paper Comparison":
    
        st.title(
            "📚 Multi-Paper Comparison"
        )
    
        papers = load_papers(
        
            st.session_state.username
        )
    
        if len(papers) < 2:
        
            st.warning(
                "Upload at least 2 papers."
            )
    
        else:
        
            paper_names = [
            
                paper[1]
    
                for paper in papers
            ]
    
            selected_papers = st.multiselect(
            
                "Select Papers",
    
                paper_names
            )
    
            if st.button(
                "Compare Papers"
            ):
    
                if len(selected_papers) < 2:
                
                    st.warning(
                        "Select at least 2 papers."
                    )
    
                else:
                
                    from src.database import (
                        cursor
                    )
    
                    paper_contents = []
    
                    for paper_name in selected_papers:
                    
                        cursor.execute(
                        
                            """
    
                            SELECT extracted_text
    
                            FROM research_papers
    
                            WHERE filename=?
    
                            """,
    
                            (paper_name,)
                        )
    
                        result = cursor.fetchone()
    
                        if result:
                        
                            paper_contents.append(
                            
                                f"""
    
                                PAPER:
    
                                {paper_name}
    
                                CONTENT:
    
                                {result[0][:5000]}
    
                                """
                            )
    
                    comparison_prompt = f"""
    
    Compare the following research papers.
    
    {chr(10).join(paper_contents)}
    
    Provide:
    
    1. Methodology comparison
    
    2. Dataset comparison
    
    3. Result comparison
    
    4. Limitations
    
    5. Future work
    
    6. Which paper performs best
    
    """
    
                    comparison = research_chat(
                    
                        chr(10).join(
                            paper_contents
                        ),
    
                        comparison_prompt
                    )
    
                    st.markdown("---")
    
                    st.subheader(
                        "📊 AI Comparison"
                    )
    
                    st.write(
                        comparison
                    )

    # =====================================
    # Research Gap Analysis Page
    # =====================================

    elif menu == "Research Gap Detector":
    
        st.title(
            "🔬 AI Research Gap Detector"
        )

        papers = load_papers(
        
            st.session_state.username
        )

        if len(papers) < 2:
        
            st.warning(
                "Upload at least 2 papers."
            )

        else:
        
            paper_names = [
            
                paper[1]

                for paper in papers
            ]

            selected_papers = st.multiselect(
            
                "Select Papers",

                paper_names
            )

            if st.button(
                "Detect Research Gaps"
            ):

                if len(selected_papers) < 2:
                
                    st.warning(
                        "Select at least 2 papers."
                    )

                else:
                
                    from src.database import (
                        cursor
                    )

                    paper_contents = []

                    for paper_name in selected_papers:
                    
                        cursor.execute(
                        
                            """

                            SELECT extracted_text

                            FROM research_papers

                            WHERE filename=?

                            """,

                            (paper_name,)
                        )

                        result = cursor.fetchone()

                        if result:
                        
                            paper_contents.append(
                            
                                f"""

                                PAPER:
                                {paper_name}

                                CONTENT:
                                {result[0][:5000]}
                                """
                            )

                    analysis = detect_research_gaps(
                    
                        "\n\n".join(
                            paper_contents
                        )
                    )

                    save_gap_analysis(
                    
                        st.session_state.username,

                        analysis
                    )

                    st.markdown("---")

                    st.subheader(
                        "🔍 Research Gap Analysis"
                    )

                    st.write(
                        analysis
                    )

                    st.download_button(
                    
                        "📥 Download Analysis",

                        analysis,

                        file_name="research_gap_analysis.txt"
                    )
    # ===================================
    # Gap Analysis History
    # =====================================

    elif menu == "Gap Analysis History":
        
        st.title(
            "📚 Research Gap History"
        )
    
        history = load_gap_history(
        
            st.session_state.username
        )
    
        if history:
        
            for item in history:
            
                with st.expander(
                
                    f"Analysis • {item[1]}"
                ):
    
                    st.write(
                        item[0]
                    )
    
        else:
        
            st.info(
                "No research gap analyses generated yet."
            )

    # =====================================
    # ADMIN DASHBOARD
    # ====================================
    elif menu == "Literature Review Generator":
    
        st.title(
            "📚 AI Literature Review Generator"
        )
    
        papers = load_papers(
        
            st.session_state.username
        )
    
        if len(papers) < 2:
        
            st.warning(
                "Upload at least 2 papers."
            )
    
        else:
        
            paper_names = [
            
                paper[1]
    
                for paper in papers
            ]
    
            selected_papers = st.multiselect(
            
                "Select Research Papers",
    
                paper_names
            )
    
            if st.button(
                "Generate Literature Review"
            ):
    
                if len(selected_papers) < 2:
                
                    st.warning(
                        "Select at least 2 papers."
                    )
    
                else:
                
                    from src.database import (
                        cursor
                    )
    
                    paper_contents = []
    
                    for paper_name in selected_papers:
                    
                        cursor.execute(
                        
                            """
    
                            SELECT extracted_text
    
                            FROM research_papers
    
                            WHERE filename=?
    
                            """,
    
                            (paper_name,)
                        )
    
                        result = cursor.fetchone()
    
                        if result:
                        
                            paper_contents.append(
                            
                                f"""
    
                                PAPER:
    
                                {paper_name}
    
                                CONTENT:
    
                                {result[0][:5000]}
    
                                """
                            )
    
                    review = generate_literature_review(
                    
                        "\n\n".join(
                            paper_contents
                        )
                    )

                    

                    save_review(
                    
                        st.session_state.username,

                        review
                    )


                    st.markdown("---")
    
                    st.subheader(
                        "📖 Literature Review"
                    )
    
                    st.write(review)
    
                    st.download_button(
                    
                        "📥 Download Review",
    
                        review,
    
                        file_name="literature_review.txt"
                    )

    # =====================================
    # Analytics Dashboard
    #  =====================================

    elif menu == "Analytics Dashboard":

        st.title(
            "📊 Research Analytics Dashboard"
        )

        paper_df = get_paper_analytics()

        chat_df = get_chat_analytics()

        review_count = get_review_count()

        gap_count = get_gap_count()

        # =====================================
        # KPI CARDS
        # =====================================

        total_papers = (
            paper_df["Paper Count"].sum()
            if not paper_df.empty
            else 0
        )

        total_questions = (
            chat_df["Questions"].sum()
            if not chat_df.empty
            else 0
        )

        col1, col2, col3, col4 = st.columns(4)

        with col1:

            st.metric(
                "Research Papers",
                total_papers
            )

        with col2:

            st.metric(
                "Questions Asked",
                total_questions
            )

        with col3:

            st.metric(
                "Literature Reviews",
                review_count
            )

        with col4:

            st.metric(
                "Gap Analyses",
                gap_count
            )

        st.markdown("---")

        # =====================================
        # PAPER ANALYTICS
        # =====================================

        if not paper_df.empty:

            st.subheader(
                "📄 Papers by User"
            )

            paper_chart = px.bar(

                paper_df,

                x="User",

                y="Paper Count",

                title="Research Papers Uploaded"
            )

            st.plotly_chart(

                paper_chart,

                use_container_width=True
            )

        # =====================================
        # CHAT ANALYTICS
        # =====================================

        if not chat_df.empty:

            st.subheader(
                "🧠 Most Queried Papers"
            )

            chat_chart = px.pie(

                chat_df,

                names="Paper",

                values="Questions",

                title="Research Chat Usage"
            )

            st.plotly_chart(

                chat_chart,

                use_container_width=True
            )

    # =====================================
    # PRESENTATION GENERATOR
    # =====================================

    elif menu == "Presentation Generator":

        st.title(
            "🎓 AI Research Presentation Generator"
        )

        papers = load_papers(
            st.session_state.username
        )

        if not papers:

            st.warning(
                "Upload research papers first."
            )

        else:

            paper_names = [

                paper[1]

                for paper in papers
            ]

            selected_paper = st.selectbox(

                "Select Paper",

                paper_names
            )

            presentation_type = st.selectbox(

                "Presentation Type",

                [

                    "Research Presentation",

                    "Conference Presentation",

                    "Seminar Presentation",

                    "Thesis Defense"
                ]
            )

            if st.button(
                "Generate Presentation"
            ):

                from src.database import cursor

                cursor.execute(

                    """

                    SELECT extracted_text

                    FROM research_papers

                    WHERE filename=?

                    """,

                    (selected_paper,)
                )

                result = cursor.fetchone()

                if result:

                    paper_text = result[0]

                    presentation = generate_presentation(

                        paper_text,

                        presentation_type
                    )

                    save_presentation(

                        st.session_state.username,

                        presentation
                    )

                    st.markdown("---")

                    st.subheader(
                        "📊 Generated Presentation"
                    )

                    st.write(
                        presentation
                    )

                    st.download_button(

                        "📥 Download Presentation Content",

                        presentation,

                        file_name="presentation.txt"
                    )

    # =====================================
    # PRESENTATION HISTORY
    # =====================================

    elif menu == "Presentation History":

        st.title(
            "📚 Presentation History"
        )

        history = load_presentations(

            st.session_state.username
        )

        if history:

            for item in history:

                with st.expander(

                    f"Presentation • {item[1]}"
                ):

                    st.write(
                        item[0]
                    )

        else:

            st.info(
                "No presentations generated."
            )

    # =====================================
    # Proposal & Thesis Generator
    #=====================================

    elif menu == "Proposal & Thesis Generator":

        st.title(
            "📝 AI Research Proposal & Thesis Generator"
        )

        research_topic = st.text_input(

            "Research Topic",

            placeholder="Example: AI-based Healthcare Diagnosis"
        )

        proposal_type = st.selectbox(

            "Document Type",

            [

                "Research Proposal",

                "Thesis Outline",

                "Project Proposal",

                "Dissertation Plan",

                "Research Methodology Document"
            ]
        )

        if st.button(
            "Generate Document"
        ):

            if research_topic:

                with st.spinner(
                    "Generating academic document..."
                ):

                    document = generate_thesis(

                        research_topic,

                        proposal_type
                    )

                    save_thesis_document(

                        st.session_state.username,

                        proposal_type,

                        document
                    )

                st.success(
                    "Document Generated Successfully"
                )

                st.markdown("---")

                st.write(document)

                st.download_button(

                    "📥 Download Document",

                    document,

                    file_name="research_document.txt"
                )
    # =====================================
    # Thesis History
    # =====================================

    elif menu == "Thesis History":

        st.title(
            "📚 Thesis & Proposal History"
        )

        history = load_thesis_documents(

            st.session_state.username
        )

        if history:

            for item in history:

                with st.expander(

                    f"{item[0]} • {item[2]}"
                ):

                    st.write(
                        item[1]
                    )

        else:

            st.info(
                "No generated documents."
            )

    # =====================================
    # Team Workspace
    # =====================================

    elif menu == "Team Workspace":

        st.title(
            "🌐 Team Research Workspace"
        )
    
        team_name = st.text_input(
            "Create Team"
        )
    
        if st.button(
            "Create Team"
        ):
    
            create_team(
            
                team_name,
    
                st.session_state.username
            )
    
            st.success(
                "Team Created"
            )
    
        teams = get_teams(
        
            st.session_state.username
        )
    
        if teams:
        
            for team in teams:
            
                st.markdown("---")
    
                st.subheader(
                    team[1]
                )
    
                project_name = st.text_input(
                
                    "Project Name",
    
                    key=f"project_{team[0]}"
                )
    
                description = st.text_area(
                
                    "Project Description",
    
                    key=f"desc_{team[0]}"
                )
    
                if st.button(
                
                    "Create Project",
    
                    key=f"create_{team[0]}"
                ):
    
                    create_project(
                    
                        project_name,
    
                        team[0],
    
                        description
                    )
    
                    st.rerun()
    
                projects = load_projects(
                    team[0]
                )
    
                for project in projects:
                
                    st.info(
                        project[1]
                    )

    # =====================================
    # ADMIN DASHBOARD
    # =====================================

    elif menu == "Admin Dashboard":

        st.title(
            "🛡️ Enterprise Admin Dashboard"
        )

        stats = get_platform_stats()
    
        col1,col2,col3,col4 = st.columns(4)
    
        with col1:
            st.metric(
                "Users",
                stats["users"]
            )
    
        with col2:
            st.metric(
                "Papers",
                stats["papers"]
            )
    
        with col3:
            st.metric(
                "Chats",
                stats["chats"]
            )
    
        with col4:
            st.metric(
                "Reviews",
                stats["reviews"]
            )

        users = get_all_users()

        pending_users = get_pending_users()

        col1, col2 = st.columns(2)

        with col1:

            st.metric(
                "Total Users",
                len(users)
            )

        with col2:

            st.metric(
                "Pending Approvals",
                len(pending_users)
            )

        st.markdown("---")

        # =====================================
        # PENDING APPROVALS
        # =====================================

        st.subheader(
            "⏳ Pending User Approvals"
        )

        if pending_users:

            for user in pending_users:

                uid = user[0]

                username = user[1]

                role = user[3]

                col1, col2 = st.columns([4,1])

                with col1:

                    st.write(
                        f"👤 {username} ({role})"
                    )

                with col2:

                    if st.button(
                        "Approve",
                        key=f"approve_{uid}"
                    ):

                        approve_user(uid)

                        st.success(
                            f"{username} approved."
                        )

                        st.rerun()

        else:

            st.success(
                "No pending users."
            )

        st.markdown("---")

        # =====================================
        # USER MANAGEMENT
        # =====================================

        st.subheader(
            "👥 User Management"
        )

        for user in users:

            uid = user[0]

            username = user[1]

            email = user[2]

            role = user[3]

            approved = user[4]

            with st.expander(

                f"{username} | {role}"

            ):

                st.write(
                    f"Email: {email}"
                )

                st.write(
                    f"Approved: {'Yes' if approved else 'No'}"
                )

                if role == "admin":

                    st.info(
                        "Protected Admin Account"
                    )

                else:

                    new_role = st.selectbox(

                        "Change Role",

                        [

                            "student",

                            "researcher"
                        ],

                        key=f"role_{uid}"
                    )

                    col1, col2 = st.columns(2)

                    with col1:

                        if st.button(

                            "Update Role",

                            key=f"update_{uid}"
                        ):

                            update_role(

                                uid,

                                new_role
                            )

                            st.success(
                                "Role Updated"
                            )

                            st.rerun()

                    with col2:

                        if st.button(

                            "Delete User",

                            key=f"delete_{uid}"
                        ):

                            delete_user(uid)

                            st.success(
                                "User Deleted"
                            )

                            st.rerun()