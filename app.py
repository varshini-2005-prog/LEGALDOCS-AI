from flask import Flask, request, render_template
import os

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        file = request.files["file"]
        upload_dir = "uploads"
        os.makedirs(upload_dir, exist_ok=True)
        file_path = os.path.join(upload_dir, file.filename)
        file.save(file_path)

        # Instead of calling Azure/OpenAI → just show a static demo summary + image
        summary = "🔑 Key Clauses Extracted:\n- Confidentiality Agreement\n- Termination Clause\n- Liability Limitations"
        text = "This is a demo extracted text from the uploaded legal document."

        return render_template("result.html", summary=summary, text=text, show_image=True)

    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)
