import os

from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    send_from_directory
)
from werkzeug.utils import secure_filename

from config import SECRET_KEY

from parser import parse_uploaded_policies
from conflict_detector import detect_conflicts
from redundancy_detector import detect_duplicates
from stale_detector import detect_stale
from compliance_checker import calculate_compliance
from impact_analysis import analyze_impact
from ai_suggestions import generate_ai_suggestions
from graph_builder import generate_graph
from report_generator import generate_report


app = Flask(__name__)

app = Flask(__name__)

LATEST_ANALYSIS = {}

app.config["SECRET_KEY"] = SECRET_KEY

UPLOAD_FOLDER = "uploads"

REPORT_FOLDER = "reports"

GRAPH_FOLDER = "static/graphs"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

os.makedirs(REPORT_FOLDER, exist_ok=True)

os.makedirs(GRAPH_FOLDER, exist_ok=True)

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
ALLOWED_EXTENSIONS = {

    "txt",

    "md"

}


def allowed_file(filename):

    return (

        "." in filename

        and

        filename.rsplit(".",1)[1].lower()

        in ALLOWED_EXTENSIONS

    )


@app.route("/")

def home():

    return render_template(

        "index.html"

    )


@app.route("/upload")

def upload():

    return render_template(

        "upload.html"

    )
@app.route(

    "/analyze",

    methods=["POST"]

)

def analyze():
    

    if "files" not in request.files:

        return redirect(

            url_for("upload")

        )

    uploaded_files = request.files.getlist(

        "files"

    )

    saved_files = []

    for file in uploaded_files:

        if file.filename == "":

            continue

        if allowed_file(file.filename):

            filename = secure_filename(

                file.filename

            )

            filepath = os.path.join(

                app.config["UPLOAD_FOLDER"],

                filename

            )

            file.save(filepath)

            saved_files.append(filepath)
        # ----------------------------------------
    # Parse Policies
    # ----------------------------------------

    parsed_policies = parse_uploaded_policies(saved_files)

    # ----------------------------------------
    # Run AI Modules
    # ----------------------------------------

    conflicts = detect_conflicts(parsed_policies)

    duplicates = detect_duplicates(parsed_policies)

    stale = detect_stale(parsed_policies)

    compliance = calculate_compliance(

        len(saved_files),

        conflicts,

        duplicates,

        stale

    )

    impacts = analyze_impact(

        parsed_policies

    )

    suggestions = generate_ai_suggestions(

        conflicts,

        duplicates,

        stale,

        compliance

    )

    # ----------------------------------------
    # Generate Knowledge Graph
    # ----------------------------------------

    graph_file = os.path.join(

        GRAPH_FOLDER,

        "knowledge_graph.html"

    )

    generate_graph(

        parsed_policies,

        graph_file

    )

    # ----------------------------------------
    # Generate PDF Report
    # ----------------------------------------

    pdf_file = os.path.join(

        REPORT_FOLDER,

        "PolicyLens_Report.pdf"

    )

    generate_report(

        pdf_file,

        compliance,

        conflicts,

        duplicates,

        stale,

        suggestions,

        impacts

    )
    dashboard = {

        "total": len(saved_files),

        "conflicts": len(conflicts),

        "duplicates": len(duplicates),

        "stale": len(stale),

        "score": compliance["score"]

    }

    return render_template(

        "dashboard.html",

        dashboard=dashboard,

        conflicts=conflicts,

        duplicates=duplicates,

        stale=stale,

        suggestions=suggestions,

        impacts=impacts,

        pdf="PolicyLens_Report.pdf"

    )
# ======================================================
# Dashboard Route
# ======================================================

@app.route("/dashboard")
def dashboard():

    if not LATEST_ANALYSIS:

        return redirect(url_for("upload"))

    return render_template(

        "dashboard.html",

        dashboard=LATEST_ANALYSIS["dashboard"],

        conflicts=LATEST_ANALYSIS["conflicts"],

        duplicates=LATEST_ANALYSIS["duplicates"],

        stale=LATEST_ANALYSIS["stale"],

        suggestions=LATEST_ANALYSIS["suggestions"],

        impacts=LATEST_ANALYSIS["impacts"],

        pdf=LATEST_ANALYSIS["pdf"]

    )


# ======================================================
# Graph Route
# ======================================================
@app.route("/graph")
def graph():

    graph_path = os.path.join(
        GRAPH_FOLDER,
        "knowledge_graph.html"
    )

    if os.path.exists(graph_path):

        with open(graph_path, "r", encoding="utf-8") as file:
            graph_html = file.read()

        return render_template(
            "graph.html",
            graph_available=True,
            graph_html=graph_html
        )

    return render_template(
        "graph.html",
        graph_available=False,
        graph_html=""
    )
# ======================================================
# Report Route
# ======================================================

@app.route("/report")
def report():

    if not LATEST_ANALYSIS:

        return redirect(url_for("upload"))

    return render_template(

        "report.html",

        dashboard=LATEST_ANALYSIS["dashboard"],

        pdf=LATEST_ANALYSIS["pdf"]

    )
# ======================================================
# Download Report
# ======================================================

@app.route("/download/<filename>")
def download(filename):

    return send_from_directory(

        REPORT_FOLDER,

        filename,

        as_attachment=True

    )


# ======================================================
# Run Flask
# ======================================================

if __name__ == "__main__":

    app.run(

        host="0.0.0.0",

        port=5000,

        debug=True

    )
            
