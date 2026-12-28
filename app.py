"""MailGuard - klasifikasi email Spam / Ham dengan model TF-IDF + Linear SVM."""

import csv
import io
from html import escape
from pathlib import Path

import joblib
import streamlit as st

from icons import PAPER_PLANE, READY_ILLUSTRATION, icon, icon_url, img

BASE_DIR = Path(__file__).parent
MODEL_PATH = BASE_DIR / "models" / "spam_email_model.joblib"

# Mapping label sesuai notebook training: 0 = ham, 1 = spam
LABELS = {0: "ham", 1: "spam"}
RESULT_NAMES = {"spam": "Spam", "ham": "Ham / Normal", "unknown": "Not recognized", "empty": "Skipped"}
ROWS_PER_PAGE = 8
MAX_FILE_MB = 20

PAGES = [
    ("Email Classification", "mail", "Email Spam Detection",
     "Check a single email or upload a dataset to classify multiple emails at once."),
    ("Model Evaluation", "chart-column", "Model Evaluation",
     "Compare how well each algorithm distinguishes spam from legitimate email."),
    ("About the Project", "info", "About the Project",
     "MailGuard is a text mining capstone project on email classification."),
]

SAMPLE_EMAILS = {
    "Suspicious promotion": "Congratulations! You have won $5,000!\n\nClick here to claim your prize: "
                            "https://rewards.example/claim\n\nEnter your bank details now before this offer expires.",
    "Work email": "Hi team,\n\nOur project meeting starts at 10:00 tomorrow in the main conference room. Please bring "
                  "a short update on your progress so we can discuss next steps.\n\nThanks,\nDina",
    "Personal email": "Hi Rani,\n\nHow are you? I'll be in Bandung this Saturday. Would you like to meet for lunch "
                      "at our usual spot? Let me know if you're free!\n\nBest,\nAyu",
}

# Hasil evaluasi pada 16.674 email uji (model hasil 5-fold CV & tuning di email_spam_classification.ipynb)
EVALUATION = [  # algoritma, accuracy, precision (spam), recall (spam), F1 (spam)
    ("Multinomial Naive Bayes", "97.56%", "99.13%", "96.20%", "97.64%"),
    ("Logistic Regression", "99.18%", "98.90%", "99.54%", "99.22%"),
    ("Linear SVM", "99.42%", "99.22%", "99.68%", "99.45%"),
]
CONFUSION_MATRICES = {
    # Baris: kelas aktual (Ham, Spam); kolom: prediksi (Ham, Spam)
    "Multinomial Naive Bayes": [[7833, 74], [333, 8434]],
    "Logistic Regression": [[7810, 97], [40, 8727]],
    "Linear SVM": [[7838, 69], [28, 8739]],
}


# ---------------------------------------------------------------- model
@st.cache_resource
def load_model():
    """Pipeline berisi TfidfVectorizer + LinearSVC, dimuat sekali saja."""
    return joblib.load(MODEL_PATH)


def classify(texts):
    """Kembalikan 'spam', 'ham', 'empty', atau 'unknown' untuk setiap teks."""
    model = load_model()
    # Preprocessing sama dengan training: hanya strip. Sisanya dikerjakan TfidfVectorizer.
    texts = [text.strip() for text in texts]
    features = model.named_steps["tfidf"].transform(texts)
    predictions = model.predict(texts)

    results = []
    for i, text in enumerate(texts):
        if not text:
            results.append("empty")
        elif features[i].nnz == 0:  # tidak ada satu pun kata yang dikenal vocabulary
            results.append("unknown")
        else:
            results.append(LABELS[int(predictions[i])])
    return results


# ---------------------------------------------------------------- CSV
def read_csv_file(uploaded):
    """Baca file CSV menjadi list baris. Melempar ValueError jika tidak valid."""
    if not uploaded.name.lower().endswith(".csv"):
        raise ValueError("Choose a file with the .csv extension.")
    if uploaded.size > MAX_FILE_MB * 1024 * 1024:
        raise ValueError(f"The file exceeds {MAX_FILE_MB} MB. Split the dataset into smaller files.")
    try:
        content = uploaded.getvalue().decode("utf-8-sig").rstrip()
    except UnicodeDecodeError:
        raise ValueError("Could not read the file. Save it as a UTF-8 CSV.")
    if not content:
        raise ValueError("The file is empty. Choose a CSV file containing email text.")

    csv.field_size_limit(MAX_FILE_MB * 1024 * 1024)
    first_line = content.splitlines()[0]
    delimiter = next((d for d in ",;\t" if len(next(csv.reader([first_line], delimiter=d))) > 1), ",")
    try:
        rows = [row for row in csv.reader(io.StringIO(content, newline=""), delimiter=delimiter, strict=True) if row]
    except csv.Error:
        rows = []
    if not rows or any(len(row) != len(rows[0]) for row in rows):
        raise ValueError("Inconsistent CSV format. Check the column delimiter and wrap email text "
                         "containing delimiters or line breaks in double quotes.")
    return rows


def detect_text_column(header):
    """Tebak kolom isi email dan apakah baris pertama berupa nama kolom."""
    names = [h.strip().lower().replace(" ", "").replace("_", "").replace("-", "") for h in header]
    text_names = ["text", "teks", "body", "emailtext", "emailbody", "isiemail", "pesan", "message", "content", "isi"]
    column = next((i for i, name in enumerate(names) if name in text_names), None)
    has_header = column is not None or any(n in ["email", "id", "subject", "subjek", "pengirim"] for n in names)
    if column is None:
        column = names.index("email") if "email" in names else 0
    return column, has_header


def to_csv(rows):
    """CSV untuk diunduh. Sel berawalan =, +, -, @ diberi ' agar tidak dibaca sebagai rumus Excel."""
    buffer = io.StringIO()
    writer = csv.writer(buffer, quoting=csv.QUOTE_ALL)
    for row in rows:
        writer.writerow([f"'{cell}" if cell.startswith(("=", "+", "-", "@", "\t", "\r")) else cell for cell in row])
    return buffer.getvalue().encode("utf-8-sig")


# ---------------------------------------------------------------- callbacks
def go_to(page):
    st.session_state.page = page


def set_tab(tab):
    st.session_state.tab = tab


def set_matrix_model(model):
    st.session_state.matrix_model = model


def set_email(text):
    st.session_state.email = text
    st.session_state.checked = None
    st.session_state.sample_menu = False


def check_email():
    text = st.session_state.email
    st.session_state.checked = (text, classify([text])[0])


def reset_results():
    st.session_state.results = None
    st.session_state.table_page = 0


def load_upload():
    uploaded = st.session_state[f"upload_{st.session_state.upload_id}"]
    st.session_state.upload_id += 1  # uploader baru, agar file lama tidak tertinggal di kotak upload
    reset_results()
    st.session_state.upload_error = ""
    if uploaded is None:
        return
    try:
        rows = read_csv_file(uploaded)
    except ValueError as error:
        st.session_state.upload_error = str(error)
        return
    st.session_state.dataset = {"name": uploaded.name, "rows": rows}
    st.session_state.column, st.session_state.has_header = detect_text_column(rows[0])


def remove_file():
    st.session_state.dataset = None
    reset_results()


def check_dataset(texts):
    st.session_state.results = classify(texts)
    st.session_state.table_page = 0


def change_table_page(step):
    st.session_state.table_page += step


# ---------------------------------------------------------------- tampilan
def card_title(icon_name, title):
    return f'<h2 class="card-title"><span>{icon(icon_name, 20)}</span>{title}</h2>'


def note(text, css_class="note"):
    st.html(f'<p class="{css_class}">{icon("info", 16, "info-icon", "#4688bd")}<span>{text}</span></p>')


def table(headers, rows, css_class=""):
    """Tabel HTML. Isi sel harus sudah di-escape oleh pemanggil."""
    head = "".join(f"<th>{h}</th>" for h in headers)
    body = "".join("<tr>" + "".join(f"<td>{cell}</td>" for cell in row) + "</tr>" for row in rows)
    return f'<table class="data {css_class}"><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table>'


def f1_comparison_chart():
    """Grafik F1 spam dengan skala yang mengikuti desain Figma (97–100%)."""
    items = []
    for name, _, _, _, score in EVALUATION:
        value = float(score.rstrip("%"))
        position = max(0, min(100, (value - 97) / 3 * 100))
        items.append(
            '<div class="f1-row"><div class="f1-label"><span>'
            f'{escape(name)}</span><strong>{escape(score)}</strong></div>'
            f'<div class="f1-track"><span style="left:{position:.2f}%"></span></div></div>'
        )
    return ('<div class="f1-chart">' + "".join(items)
            + '<div class="f1-axis"><span>97%</span><span>98%</span>'
            '<span>99%</span><span>100%</span></div></div>')


def inject_styles():
    # Ikon tombol dipasang lewat CSS berdasarkan key widget
    button_icons = {
        "nav_0": "mail", "nav_1": "chart-column", "nav_2": "info",
        "tab_single": "mail", "tab_dataset": "file-up",
        "check_email": "scan-search", "check_all": "scan-search",
        "clear_text": "trash", "remove_file": "trash",
        "sample_csv": "download", "results_csv": "download",
    }
    css = (BASE_DIR / "styles.css").read_text(encoding="utf-8")
    css += "".join(f".st-key-{key} button::before{{--icon:{icon_url(name)}}}" for key, name in button_icons.items())
    css += f".st-key-sample_menu_box button::before{{--icon:{icon_url('files')}}}"
    css += f".st-key-sample_menu_box button::after{{--icon:{icon_url('chevron-down')}}}"
    css += f'[data-testid="stFileUploaderDropzone"]::before{{--icon:{icon_url("cloud-upload", "#304b8e")}}}'
    css += f".st-key-nav_{st.session_state.page} button{{background:#83d7ea!important;color:#1b3669!important;font-weight:600!important}}"
    active_tab = "tab_single" if st.session_state.tab == "single" else "tab_dataset"
    css += f".st-key-{active_tab} button{{border-bottom-color:#4688bd!important;color:#304b8e!important}}"
    st.html(f"<style>{css}</style>")


def sidebar():
    with st.sidebar:
        st.html(f'<div class="logo">{icon("shield-check", 40, "logo-icon", "#304b8e", "#83d7ea")}'
                '<span>Mail<b>Guard</b></span></div><p class="menu-label">MAIN MENU</p>')
        for i, (name, *_) in enumerate(PAGES):
            st.button(name, key=f"nav_{i}", on_click=go_to, args=(i,), width="stretch")
        st.html(f'<div class="sidebar-footer">{img(PAPER_PLANE, 260, "plane")}<div class="project">'
                f'{icon("graduation-cap", 38, "cap", "#83d7ea")}<div>Final Project<p>Text Mining</p></div></div></div>')


def page_header():
    _, _, title, description = PAGES[st.session_state.page]
    st.html(f'<header class="page-header"><h1>{title}</h1><p>{description}</p>'
            '<span class="badge"><i></i>Model Active</span></header>')


def result_panel(result):
    panels = {
        None: ("ready", img(READY_ILLUSTRATION, 144, "illustration"), "Ready to check",
               "Your result will appear here after you check an email."),
        "spam": ("spam", icon("shield-alert", 76, color="#e7000b"), "Spam",
                 "This email shows signs of spam. Avoid clicking suspicious links."),
        "ham": ("ham", icon("shield-check", 76, color="#009966"), "Ham / Normal",
                "This email appears legitimate and shows no obvious signs of spam."),
        "unknown": ("ready", icon("circle-alert", 76), "Not recognized",
                    "The model does not know any word in this text, so it cannot classify it. "
                    "Try a longer email written in English."),
    }
    css_class, image, title, message = panels[result]
    return f'<div class="result {css_class}">{image}<div><h3>{title}</h3><p>{message}</p></div></div>'


def single_email_tab():
    checked = st.session_state.checked
    # Hasil lama disembunyikan begitu teks diubah
    result = checked[1] if checked and checked[0] == st.session_state.email else None

    with st.container(key="input_card"):
        with st.container(key="input_head", horizontal=True, horizontal_alignment="distribute", vertical_alignment="center"):
            st.html(card_title("mail", "Email Content"))
            with st.container(key="sample_menu_box", width="content"):
                with st.popover("Use Sample Email", key="sample_menu", on_change="rerun"):
                    for name, text in SAMPLE_EMAILS.items():
                        st.button(name, key=f"sample_{name}", on_click=set_email, args=(text,), width="stretch")

        with st.container(key="email_box"):
            st.text_area("Email Content", key="email", placeholder="Paste your email here…", label_visibility="collapsed")
            count = len(st.session_state.email)
            st.html(f'<div class="counter"><span id="char-count">{count} character{"" if count == 1 else "s"}</span></div>')

        if result == "empty":
            st.html("<style>.st-key-email_box{border-color:#ff6467!important}</style>")
            st.html(f'<p class="error">{icon("circle-alert", 16, color="#e7000b")}Enter some email text before checking.</p>')

        with st.container(key="actions", horizontal=True):
            st.button("Check Email", key="check_email", type="primary", on_click=check_email)
            st.button("Clear Text", key="clear_text", on_click=set_email, args=("",))

    with st.container(key="result_card"):
        st.html(card_title("scan-line", "Classification Results") + result_panel(None if result == "empty" else result))

    note("Currently designed for English-language emails. Predictions come from the trained Linear SVM model. "
         "It does not output probabilities, so no confidence score is shown.")

    # Penghitung karakter diperbarui saat mengetik (Streamlit baru rerun setelah teks selesai diisi)
    st.html("""<script>
    if (!window.mailguardCounter) {
      window.mailguardCounter = true;
      document.addEventListener("input", (event) => {
        const counter = document.getElementById("char-count");
        if (counter && event.target.closest(".st-key-email")) {
          const n = event.target.value.length;
          counter.textContent = n + (n === 1 ? " character" : " characters");
        }
      });
    }
    </script>""", unsafe_allow_javascript=True)


def upload_dataset_tab():
    dataset = st.session_state.dataset
    with st.container(key="dataset_card"):
        with st.container(key="dataset_head", horizontal=True, horizontal_alignment="distribute", vertical_alignment="center"):
            st.html(card_title("file-spreadsheet", "Email Dataset"))
            st.download_button("Download Sample CSV", to_csv([["text"]] + [[t] for t in SAMPLE_EMAILS.values()]),
                               "sample-emails.csv", "text/csv", key="sample_csv", on_click="ignore")

        if dataset is None:
            st.file_uploader("CSV file", key=f"upload_{st.session_state.upload_id}", on_change=load_upload, label_visibility="collapsed",
                             max_upload_size=MAX_FILE_MB)
            if st.session_state.upload_error:
                st.html(f'<p class="error">{escape(st.session_state.upload_error)}</p>')
            note("Use one row per email and a column for the email content, such as <strong>text</strong>. "
                 "No label column is required.<br>After choosing a file, select the column containing the email text.",
                 "hint")
        else:
            rows = dataset["rows"]
            has_header = st.session_state.has_header
            data = rows[1:] if has_header else rows
            columns = [name if has_header and name.strip() else f"Column {i + 1}" for i, name in enumerate(rows[0])]

            with st.container(key="file_bar", horizontal=True, horizontal_alignment="distribute", vertical_alignment="center"):
                st.html(f'<span class="file-name">{escape(dataset["name"])} · {len(data)} '
                        f'{"row" if len(data) == 1 else "rows"}</span>')
                st.button("Remove File", key="remove_file", on_click=remove_file, type="tertiary")

            with st.container(key="options", horizontal=True, vertical_alignment="center"):
                st.html('<span class="option-label">Email text column</span>', width="content")
                column = st.selectbox("Email text column", range(len(columns)), key="column", width=208,
                                      format_func=lambda i: columns[i][:50], on_change=reset_results,
                                      label_visibility="collapsed")
                st.checkbox("First row contains column names", key="has_header", on_change=reset_results)
                st.space("stretch")
                texts = [row[column] for row in data]
                has_text = any(text.strip() for text in texts)
                done = st.session_state.results is not None
                st.button("Check Complete" if done else "Check All Emails", key="check_all", type="primary",
                          disabled=done or not has_text, on_click=check_dataset, args=(texts,))
            if not has_text:
                st.html('<p class="error">No email text found. Check the selected column and first-row setting.</p>')

    if dataset is not None:
        results_card(columns, data, texts)

    note("Designed for English-language emails. Files are processed only by this app and are not stored. "
         "Results are predictions from the trained model.")


def results_card(columns, data, texts):
    results = st.session_state.results
    with st.container(key="table_card"):
        with st.container(key="table_head", horizontal=True, horizontal_alignment="distribute", vertical_alignment="center"):
            st.html(card_title("table-2", "Classification Results" if results else "Dataset Preview"))
            if results:
                output = [columns + ["predicted_result"]] + [row + [RESULT_NAMES[r]] for row, r in zip(data, results)]
                st.download_button("Download Results as CSV", to_csv(output), "mailguard-results.csv", "text/csv",
                                   key="results_csv", on_click="ignore")

        if results:
            summary = (f"Spam: {results.count('spam')} · Ham: {results.count('ham')} · "
                       f"Skipped: {results.count('empty')}")
            if "unknown" in results:
                summary += f" · Not recognized: {results.count('unknown')}"
        else:
            summary = "Review the selected column. Rows with empty email text will be skipped."

        start = st.session_state.table_page * ROWS_PER_PAGE
        rows = []
        for i in range(start, min(start + ROWS_PER_PAGE, len(texts))):
            content = escape(texts[i].strip()[:300] or "Empty text")
            row = [str(i + 1), f'<div class="truncate" title="{content}">{content}</div>']
            if results:
                row.append(f'<span class="label-{results[i]}">{RESULT_NAMES[results[i]]}</span>')
            rows.append(row)
        headers = ["No.", "Email content"] + (["Predicted result"] if results else [])
        st.html(f'<p class="summary">{summary}</p>' + table(headers, rows, "emails"))

        pages = -(-len(texts) // ROWS_PER_PAGE)
        if pages > 1:
            page = st.session_state.table_page
            with st.container(key="pager", horizontal=True, horizontal_alignment="right", vertical_alignment="center"):
                st.button("Previous", key="previous", type="tertiary", disabled=page == 0,
                          on_click=change_table_page, args=(-1,))
                st.html(f"<span>{page + 1} / {pages}</span>", width="content")
                st.button("Next", key="next", type="tertiary", disabled=page + 1 >= pages,
                          on_click=change_table_page, args=(1,))


def classification_page():
    with st.container(key="tabs", horizontal=True):
        st.button("Single Email", key="tab_single", type="tertiary", on_click=set_tab, args=("single",))
        st.button("Upload Dataset", key="tab_dataset", type="tertiary", on_click=set_tab, args=("dataset",))
    if st.session_state.tab == "single":
        single_email_tab()
    else:
        upload_dataset_tab()


def evaluation_page():
    with st.container(key="comparison_card"):
        st.html(
            '<div class="comparison-heading">'
            + card_title("table-2", "Algorithm Comparison")
            + f'<span class="best-model">{icon("trophy", 18, color="#83d7ea")}Best model: Linear SVM</span>'
            + '</div>'
            '<p class="evaluation-context">The English email dataset was split 80:20 using stratified sampling, with 5-fold cross-validation and hyperparameter tuning performed strictly on the training set.</p>'
        )
        rows = [[name, acc, pre, rec, f1]
                for name, acc, pre, rec, f1 in EVALUATION]
        st.html(table(
            ["Algorithm", "Accuracy", "Spam Precision", "Spam Recall", "Spam F1-score"],
            rows,
            "comparison",
        ))

    matrix_column, f1_column = st.columns([1.12, 0.88], gap="large")
    with matrix_column:
        with st.container(key="matrix_card"):
            st.html(card_title("grid-2x2", "Confusion Matrix"))
            selected_model = st.session_state.matrix_model
            with st.container(key="matrix_tabs", horizontal=True):
                for index, model_name in enumerate(CONFUSION_MATRICES):
                    st.button(
                        model_name,
                        key=f"matrix_tab_{index}",
                        type="primary" if model_name == selected_model else "tertiary",
                        width="stretch",
                        on_click=set_matrix_model,
                        args=(model_name,),
                    )
            values = CONFUSION_MATRICES[selected_model]
            rows = [
                ["Ham / Normal", f"{values[0][0]:,}", f"{values[0][1]:,}"],
                ["Spam", f"{values[1][0]:,}", f"{values[1][1]:,}"],
            ]
            st.html(table(
                ["Actual class", "Predicted Ham / Normal", "Predicted Spam"],
                rows,
                "matrix",
            ))
            st.html(f'<p class="matrix-caption">{escape(selected_model)} confusion matrix on the held-out test set (16,674 emails).</p>')

    with f1_column:
        with st.container(key="f1_card"):
            st.html(card_title("chart-column", "Spam F1-score Comparison") + f1_comparison_chart())


def about_page():
    items = [
        ("Intended use", "English-language email"),
        ("Dataset", "Spam Email Classification Dataset from Kaggle"),
        ("Final dataset size", "83,370 emails after cleaning, conflict removal, and deduplication"),
        ("Labels", "1 = Spam, 0 = Ham / Normal"),
        ("Topic", "Classifying emails as spam or ham (legitimate email)"),
        ("Supported input", "A single English email or a CSV file with a column of English email text. "
                            "No labels are required."),
        ("Text representation", "TF-IDF with unigrams and bigrams (up to 100,000 features, min_df=5, sublinear TF)"),
        ("Algorithms compared", "<br>".join(row[0] for row in EVALUATION)),
    ]
    rows = "".join(f"<div><dt>{key}</dt><dd>{value}</dd></div>" for key, value in items)
    with st.container(key="about_card"):
        st.html(card_title("book-open", "Project Overview") + f"<dl>{rows}</dl>")


# ---------------------------------------------------------------- aplikasi
st.set_page_config(page_title="MailGuard – Email Classification", page_icon="🛡️", layout="wide",
                   initial_sidebar_state="expanded")

DEFAULTS = {"page": 0, "tab": "single", "email": "", "checked": None, "dataset": None, "results": None,
            "table_page": 0, "upload_error": "", "upload_id": 0, "column": 0, "has_header": True,
            "matrix_model": "Linear SVM"}
for state_key, default in DEFAULTS.items():
    st.session_state.setdefault(state_key, default)
# Streamlit menghapus nilai widget yang tidak sedang tampil; baris ini mempertahankannya saat pindah halaman
for state_key in ("email", "column", "has_header"):
    st.session_state[state_key] = st.session_state[state_key]

load_model()
inject_styles()
sidebar()
page_header()
[classification_page, evaluation_page, about_page][st.session_state.page]()
