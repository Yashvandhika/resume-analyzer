from flask import Flask, render_template, request
from pypdf import PdfReader
from analyzer import analyze

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024  # 5 MB max upload

def pdf_to_text(file) -> str:
    reader = PdfReader(file)
    return "\n".join(page.extract_text() or "" for page in reader.pages)

@app.route("/", methods=["GET", "POST"])
def home():
    result, error = None, None
    if request.method == "POST":
        jd = request.form.get("jd", "").strip()
        resume = request.form.get("resume_text", "").strip()
        f = request.files.get("resume_pdf")
        try:
            if f and f.filename:
                resume = pdf_to_text(f)
        except Exception:
            error = "Sorry, I couldn't read that PDF. Try pasting the text instead."
        if not error and (not resume or not jd):
            error = "Please give me both a resume and a job description."
        if not error:
            result = analyze(resume, jd)
    return render_template("index.html", result=result, error=error)

if __name__ == "__main__":
    app.run(debug=True)
