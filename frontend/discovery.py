"""Public job search and the hand-off to the private résumé workspace."""

from concurrent.futures import ThreadPoolExecutor

import streamlit as st

from job_discovery import EMPLOYERS, fetch_description, fetch_jobs, filter_jobs


@st.cache_data(ttl=600, max_entries=len(EMPLOYERS), show_spinner=False)
def _board_jobs(board):
    return fetch_jobs(board)


def _load_boards(boards):
    jobs, unavailable = [], []
    with ThreadPoolExecutor(max_workers=len(boards)) as pool:
        requests = {board: pool.submit(_board_jobs, board) for board in boards}
        for board, request in requests.items():
            try:
                jobs.extend(request.result())
            except (OSError, ValueError):
                unavailable.append(EMPLOYERS[board])
    return jobs, unavailable


def _use_listing(job, description):
    st.session_state.update(
        job_description_input=description,
        job_description_title_input=job.title,
        job_description_company_input=job.company,
        job_description_source_input=job.url,
        current_job_description_id=None,
        current_analysis_id=None,
        match_result=None,
        data_management_notice="Employer listing loaded. Add your résumé and run a match.",
    )


def render_job_discovery(signed_in):
    st.header("Find a job")
    st.caption("Search live listings from selected employers by title, company, or location.")
    with st.form("job_discovery_filters"):
        title_col, location_col = st.columns(2)
        keywords = title_col.text_input("Job title or company", placeholder="Data analyst")
        location = location_col.text_input("Location", placeholder="Remote or Charlotte")
        boards = st.multiselect(
            "Employers", options=list(EMPLOYERS), default=list(EMPLOYERS),
            format_func=EMPLOYERS.__getitem__,
        )
        submitted = st.form_submit_button("Search jobs", type="primary")

    if submitted:
        st.session_state.pop("discovery_selection", None)
        st.session_state.pop("discovery_description", None)
        if not boards:
            st.session_state.pop("discovery_results", None)
            st.warning("Select at least one employer.")
            return
        with st.spinner("Checking employer job boards…"):
            jobs, unavailable = _load_boards(boards)
        st.session_state.discovery_results = (
            filter_jobs(jobs, keywords, location), unavailable,
        )

    if "discovery_results" not in st.session_state:
        return
    jobs, unavailable = st.session_state.discovery_results
    if unavailable:
        st.warning("Could not reach: " + ", ".join(unavailable) + ". Try again in a moment.")
    if not jobs:
        st.info("No listings match these filters." if not unavailable else
                "No matches from the boards that responded.")
        return

    st.write(f"**{len(jobs):,} matching listings**")
    st.caption("Select an opening to see its employer link and description.")
    job = st.selectbox(
        "Matching jobs", jobs, key="discovery_selection",
        format_func=lambda item: f"{item.title} · {item.company} · {item.location}",
    )
    st.subheader(job.title)
    st.text(f"{job.company} · {job.location}")
    st.link_button("View and apply on employer site", job.url)
    if st.button("Read job description", key="discovery_read_posting"):
        st.session_state.pop("discovery_description", None)
        try:
            with st.spinner("Loading the listing…"):
                description = fetch_description(job)
            if not description:
                st.info("Read the full description on the employer site.")
            else:
                st.session_state.discovery_description = (job, description)
        except (OSError, ValueError):
            st.warning("The listing could not be loaded. Check the employer site for availability.")

    saved = st.session_state.get("discovery_description")
    if saved and saved[0] == job:
        description = saved[1]
        if signed_in:
            st.button("Use in résumé match", type="primary", on_click=_use_listing,
                      args=(job, description))
        else:
            st.caption("Sign in to compare this listing with your résumé.")
        with st.expander("Job description", expanded=True):
            st.text(description)
