import json
import re
from pathlib import Path

import pandas as pd
import streamlit as st


CATEGORIES = ["Feature", "Fix", "Improvement", "Docs", "Chore"]
REQUIRED_COLUMNS = {
    "commit_hash",
    "author",
    "date",
    "message",
    "files_changed",
    "release_tag",
}


def classify_commit(message):
    text = str(message).strip().lower()

    if re.search(r"\b(fix|fixed|fixes|bugfix|resolved|resolve)\b", text):
        return "Fix"
    if re.search(r"\b(documentation|docs?)\b", text):
        return "Docs"
    if re.search(
        r"\b(test|tests|testing|dependencies|dependency|configuration|config|"
        r"refactor|refactored|remove|removed|cleanup|clean up|logging|monitoring|"
        r"deployment|automation)\b",
        text,
    ):
        return "Chore"
    if re.search(r"\b(added|add|implemented|implement|introduced|integration)\b", text):
        return "Feature"
    if re.search(
        r"\b(improved|improve|optimized|optimize|updated|update|upgraded|"
        r"enhanced|enhance|performance|speed)\b",
        text,
    ):
        return "Improvement"
    return "Chore"


def plain_language_note(category, message):
    description = re.sub(
        r"^(added|add|implemented|implement|introduced|fixed|fixes|fix|updated|"
        r"update|improved|improve|optimized|optimize)\s+",
        "",
        str(message).strip(),
        flags=re.IGNORECASE,
    ).rstrip(".")

    friendly_terms = {
        "login functionality": "signing in to your account",
        "authentication flow": "signing in",
        "authentication bug": "signing in",
        "user registration": "creating an account",
        "multi factor authentication": "extra sign-in verification",
        "api endpoints": "ways for connected services to share information",
        "api response errors": "information returned by connected services",
        "api authentication": "access to connected services",
        "database connection": "connection to saved information",
        "database query": "loading saved information",
        "database performance": "the speed of working with saved information",
        "database indexing": "finding saved information",
        "database indexes": "finding saved information",
        "payment gateway": "making payments",
        "session management": "staying signed in",
        "file permission issue": "accessing files",
        "responsive design": "the layout on different screen sizes",
        "mobile layout": "the layout on phones",
        "dashboard rendering": "the dashboard display",
        "email delivery": "receiving email",
        "search indexing": "finding search results",
        "api timeout": "requests to connected services",
        "memory leak": "memory use",
    }
    lower_description = description.lower()
    for technical_term, friendly_term in friendly_terms.items():
        if technical_term in lower_description:
            description = re.sub(
                re.escape(technical_term),
                friendly_term,
                description,
                flags=re.IGNORECASE,
            )
            break

    if category == "Feature":
        return f"You can now use {description[0].lower() + description[1:]}."
    if category == "Fix":
        return f"We fixed an issue with {description[0].lower() + description[1:]}."
    return ""


def make_commit_records(frame):
    records = []
    for row in frame.to_dict(orient="records"):
        files_changed = pd.to_numeric(row["files_changed"], errors="coerce")
        records.append(
            {
                "commit_hash": str(row["commit_hash"]),
                "author": str(row["author"]),
                "date": str(row["date"]),
                "message": str(row["message"]),
                "files_changed": (
                    int(files_changed) if pd.notna(files_changed) else None
                ),
                "release_tag": str(row["release_tag"]),
                "category": classify_commit(row["message"]),
            }
        )
    return records


def build_release_notes(records):
    notes = [
        plain_language_note(record["category"], record["message"])
        for record in records
        if record["category"] in {"Feature", "Fix"}
    ]
    return "\n".join(f"- {note}" for note in notes)


def build_technical_changelog(records):
    return "\n".join(
        "- {date} [{category}] `{commit_hash}` — {message} "
        "(by {author}; {files_changed} files changed; {release_tag})".format(**record)
        for record in records
    )


def answer_question(question, records):
    text = question.lower()
    if any(word in text for word in ("release note", "user note", "what's new")):
        return build_release_notes(records) or "There are no feature or fix notes."

    if any(word in text for word in ("technical changelog", "commit list", "hashes")):
        return build_technical_changelog(records)

    requested_category = next(
        (category for category in CATEGORIES if category.lower() in text), None
    )
    if requested_category:
        matching = [r for r in records if r["category"] == requested_category]
        if any(word in text for word in ("show", "list", "which", "what")):
            details = "\n".join(
                f"- `{r['commit_hash']}` {r['message']}" for r in matching
            )
            return details or f"No {requested_category.lower()} commits were found."
        return f"There are {len(matching)} {requested_category.lower()} commits."

    if any(word in text for word in ("how many", "total", "commits")):
        counts = pd.Series([r["category"] for r in records]).value_counts()
        breakdown = ", ".join(
            f"{category}: {int(counts.get(category, 0))}" for category in CATEGORIES
        )
        return f"There are {len(records)} commits. Category breakdown: {breakdown}."

    return (
        "I can summarize the commit data, count or list a category, and show the "
        "user-facing release notes or technical changelog. Try asking “How many "
        "fixes?” or “Show the release notes.”"
    )


@st.cache_data
def load_notes(csv_path):
    return pd.read_csv(csv_path, dtype={"commit_hash": str, "release_tag": str})


st.set_page_config(
    page_title="Release Notes Assistant",
    page_icon="📝",
    layout="wide",
)

st.markdown(
    """
    <style>
    .stApp { background: #f7f8fc; }
    [data-testid="stMetric"] {
        background: white; padding: 18px; border-radius: 12px;
        border: 1px solid #e8eaf2;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("📝 Release Notes Assistant")
st.caption("Turn your commit history into clear release notes and a technical changelog.")

csv_path = Path(__file__).with_name("notes.csv")
if not csv_path.is_file():
    st.error(f"Could not find the project data file: {csv_path.name}")
    st.stop()

try:
    commits = load_notes(str(csv_path))
except (OSError, pd.errors.ParserError, UnicodeDecodeError) as error:
    st.error(f"Could not read {csv_path.name}: {error}")
    st.stop()

missing_columns = REQUIRED_COLUMNS.difference(commits.columns)
if missing_columns:
    st.error(
        "The CSV is missing required columns: " + ", ".join(sorted(missing_columns))
    )
    st.stop()

commits = commits.fillna("")
records = make_commit_records(commits)
commits["category"] = [record["category"] for record in records]

with st.sidebar:
    st.header("Explore commits")
    release_tags = ["All releases"] + sorted(
        tag for tag in commits["release_tag"].unique() if tag
    )
    selected_release = st.selectbox("Release", release_tags)
    selected_categories = st.multiselect(
        "Categories",
        CATEGORIES,
        default=CATEGORIES,
    )

filtered = commits[commits["category"].isin(selected_categories)]
if selected_release != "All releases":
    filtered = filtered[filtered["release_tag"] == selected_release]

filtered_records = [
    record
    for record in records
    if record["category"] in selected_categories
    and (selected_release == "All releases" or record["release_tag"] == selected_release)
]

metric_columns = st.columns(3)
metric_columns[0].metric("Commits shown", len(filtered))
metric_columns[1].metric("Releases", commits["release_tag"].nunique())
metric_columns[2].metric("Features & fixes", sum(
    record["category"] in {"Feature", "Fix"} for record in filtered_records
))

overview, notes_tab, chat_tab = st.tabs(
    ["Overview & JSON", "Release notes", "Ask the assistant"]
)

with overview:
    st.subheader("Commit categories")
    category_counts = (
        filtered["category"]
        .value_counts()
        .reindex(CATEGORIES, fill_value=0)
        .rename_axis("Category")
        .reset_index(name="Commits")
    )
    st.bar_chart(category_counts, x="Category", y="Commits", color="#6c63ff")

    st.subheader("Classified commits")
    st.dataframe(
        filtered[["commit_hash", "date", "category", "message", "release_tag"]],
        use_container_width=True,
        hide_index=True,
    )

    classified_json = json.dumps(filtered_records, indent=2, ensure_ascii=False)
    st.download_button(
        "Download classifications as JSON",
        data=classified_json,
        file_name="commit_classifications.json",
        mime="application/json",
    )
    with st.expander("View JSON"):
        st.code(classified_json, language="json")

with notes_tab:
    user_view, technical_view = st.tabs(["User-facing notes", "Technical changelog"])
    with user_view:
        st.caption("Plain-language highlights for features and fixes.")
        release_notes = build_release_notes(filtered_records)
        st.markdown(release_notes or "No feature or fix commits match these filters.")
        st.download_button(
            "Download user-facing notes",
            data=release_notes,
            file_name="release_notes.md",
            mime="text/markdown",
        )

    with technical_view:
        st.caption("Commit history with hashes and implementation details.")
        technical_notes = build_technical_changelog(filtered_records)
        st.code(technical_notes or "No commits match these filters.")
        st.download_button(
            "Download technical changelog",
            data=technical_notes,
            file_name="technical_changelog.md",
            mime="text/markdown",
        )

with chat_tab:
    st.subheader("Ask about your commit history")
    st.caption("Ask for counts, category details, release notes, or the technical changelog.")

    if "chat_history" not in st.session_state:
        st.session_state.chat_history = [
            {
                "role": "assistant",
                "content": (
                    f"I've loaded {len(records)} commits from notes.csv. "
                    "What would you like to know?"
                ),
            }
        ]

    for chat_message in st.session_state.chat_history:
        with st.chat_message(chat_message["role"]):
            st.markdown(chat_message["content"])

    question = st.chat_input("Ask about features, fixes, or releases")
    if question:
        st.session_state.chat_history.append({"role": "user", "content": question})
        response = answer_question(question, records)
        st.session_state.chat_history.append(
            {"role": "assistant", "content": response}
        )
        st.rerun()
