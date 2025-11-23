import os
import hashlib
from flask import Flask, render_template, request, flash, redirect, url_for

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "dev-secret-hashlab")


def compute_hashes(file_storage):
    data = file_storage.read()
    file_storage.seek(0)

    hashes = {
        "md5": hashlib.md5(data).hexdigest(),
        "sha1": hashlib.sha1(data).hexdigest(),
        "sha256": hashlib.sha256(data).hexdigest(),
        "sha512": hashlib.sha512(data).hexdigest(),
        "blake2b": hashlib.blake2b(data).hexdigest(),
        "sha3_256": hashlib.sha3_256(data).hexdigest(),
    }
    return hashes


@app.route("/", methods=["GET", "POST"])
def index():
    hashes_1 = None
    hashes_2 = None
    filename_1 = None
    filename_2 = None
    same_file = False

    if request.method == "POST":
        file1 = request.files.get("file1")
        file2 = request.files.get("file2")

        if not file1 or file1.filename == "":
            flash("Debes seleccionar al menos el Archivo 1.", "error")
            return redirect(url_for("index"))

        try:
            filename_1 = file1.filename
            hashes_1 = compute_hashes(file1)

            if file2 and file2.filename != "":
                filename_2 = file2.filename
                hashes_2 = compute_hashes(file2)
                same_file = hashes_1.get("sha256") == hashes_2.get("sha256")
        except Exception as e:
            flash(f"Ocurrió un error al procesar los archivos: {e}", "error")
            return redirect(url_for("index"))

    return render_template(
        "index.html",
        hashes_1=hashes_1,
        hashes_2=hashes_2,
        filename_1=filename_1,
        filename_2=filename_2,
        same_file=same_file,
    )


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)
