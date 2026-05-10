from flask import Flask, request, jsonify, render_template_string, redirect
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///mahasiswa.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)


# =========================
# MODEL DATABASE
# =========================
class Mahasiswa(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nama = db.Column(db.String(100))
    nim = db.Column(db.String(50))
    jurusan = db.Column(db.String(100))
    angkatan = db.Column(db.Integer)


with app.app_context():
    db.create_all()


# =========================
# UI WEB
# =========================
@app.route("/")
def home():

    data_mahasiswa = Mahasiswa.query.all()

    return render_template_string("""
    <html>
    <head>
        <title>Data Mahasiswa</title>
    </head>

    <body>

        <h1>Sistem Data Mahasiswa</h1>

        <h2>Tambah Mahasiswa</h2>

        <form action="/tambah-web" method="POST">

            <input type="text" name="nama" placeholder="Nama">

            <br><br>

            <input type="text" name="nim" placeholder="NIM">

            <br><br>

            <input type="text" name="jurusan" placeholder="Jurusan">

            <br><br>

            <input type="number" name="angkatan" placeholder="Angkatan">

            <br><br>

            <button type="submit">
                Tambah
            </button>

        </form>

        <hr>

        <h2>Daftar Mahasiswa</h2>

        <table border="1" cellpadding="10">

            <tr>
                <th>ID</th>
                <th>Nama</th>
                <th>NIM</th>
                <th>Jurusan</th>
                <th>Angkatan</th>
                <th>Aksi</th>
            </tr>

            {% for mhs in mahasiswa %}

            <tr>

                <td>{{ mhs.id }}</td>
                <td>{{ mhs.nama }}</td>
                <td>{{ mhs.nim }}</td>
                <td>{{ mhs.jurusan }}</td>
                <td>{{ mhs.angkatan }}</td>

                <td>
                    <a href="/hapus-web/{{ mhs.id }}">
                        Hapus
                    </a>
                </td>

            </tr>

            {% endfor %}

        </table>

    </body>
    </html>
    """, mahasiswa=data_mahasiswa)


# =========================
# TAMBAH DATA DARI WEB
# =========================
@app.route("/tambah-web", methods=["POST"])
def tambah_web():

    mahasiswa_baru = Mahasiswa(
        nama=request.form["nama"],
        nim=request.form["nim"],
        jurusan=request.form["jurusan"],
        angkatan=request.form["angkatan"]
    )

    db.session.add(mahasiswa_baru)
    db.session.commit()

    return redirect("/")


# =========================
# HAPUS DATA DARI WEB
# =========================
@app.route("/hapus-web/<int:id>")
def hapus_web(id):

    mahasiswa = Mahasiswa.query.get(id)

    if mahasiswa:
        db.session.delete(mahasiswa)
        db.session.commit()

    return redirect("/")


# =========================
# API GET
# =========================
@app.route("/api/mahasiswa", methods=["GET"])
def get_mahasiswa():

    semua_mahasiswa = Mahasiswa.query.all()

    hasil = []

    for mhs in semua_mahasiswa:

        hasil.append({
            "id": mhs.id,
            "nama": mhs.nama,
            "nim": mhs.nim,
            "jurusan": mhs.jurusan,
            "angkatan": mhs.angkatan
        })

    return jsonify(hasil)


# =========================
# API POST
# =========================
@app.route("/api/mahasiswa", methods=["POST"])
def tambah_mahasiswa():

    data = request.get_json()

    mahasiswa_baru = Mahasiswa(
        nama=data["nama"],
        nim=data["nim"],
        jurusan=data["jurusan"],
        angkatan=data["angkatan"]
    )

    db.session.add(mahasiswa_baru)
    db.session.commit()

    return jsonify({
        "message": "Data berhasil ditambahkan"
    })


# =========================
# API DELETE
# =========================
@app.route("/api/mahasiswa/<int:id>", methods=["DELETE"])
def hapus_mahasiswa(id):

    mahasiswa = Mahasiswa.query.get(id)

    if mahasiswa is None:
        return jsonify({
            "message": "Data tidak ditemukan"
        }), 404

    db.session.delete(mahasiswa)
    db.session.commit()

    return jsonify({
        "message": "Data berhasil dihapus"
    })

from flask import Flask, request, jsonify, render_template_string, redirect
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///mahasiswa.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)


class Mahasiswa(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nama = db.Column(db.String(100))
    nim = db.Column(db.String(50))
    jurusan = db.Column(db.String(100))
    angkatan = db.Column(db.Integer)


with app.app_context():
    db.create_all()


@app.route("/")
def home():
    data_mahasiswa = Mahasiswa.query.all()

    return render_template_string("""
    <html>
    <head>
        <title>Data Mahasiswa</title>
    </head>
    <body>

        <h1>Sistem Data Mahasiswa</h1>

        <h2>Tambah Mahasiswa</h2>

        <form action="/tambah-web" method="POST">
            <input type="text" name="nama" placeholder="Nama"><br><br>
            <input type="text" name="nim" placeholder="NIM"><br><br>
            <input type="text" name="jurusan" placeholder="Jurusan"><br><br>
            <input type="number" name="angkatan" placeholder="Angkatan"><br><br>
            <button type="submit">Tambah</button>
        </form>

        <hr>

        <h2>Daftar Mahasiswa</h2>

        <table border="1" cellpadding="10">
            <tr>
                <th>ID</th>
                <th>Nama</th>
                <th>NIM</th>
                <th>Jurusan</th>
                <th>Angkatan</th>
                <th>Aksi</th>
            </tr>

            {% for mhs in mahasiswa %}
            <tr>
                <td>{{ mhs.id }}</td>
                <td>{{ mhs.nama }}</td>
                <td>{{ mhs.nim }}</td>
                <td>{{ mhs.jurusan }}</td>
                <td>{{ mhs.angkatan }}</td>
                <td>
                    <a href="/edit-web/{{ mhs.id }}">Edit</a>
                    |
                    <a href="/hapus-web/{{ mhs.id }}">Hapus</a>
                </td>
            </tr>
            {% endfor %}
        </table>

    </body>
    </html>
    """, mahasiswa=data_mahasiswa)


@app.route("/tambah-web", methods=["POST"])
def tambah_web():
    mahasiswa_baru = Mahasiswa(
        nama=request.form["nama"],
        nim=request.form["nim"],
        jurusan=request.form["jurusan"],
        angkatan=request.form["angkatan"]
    )

    db.session.add(mahasiswa_baru)
    db.session.commit()

    return redirect("/")


@app.route("/edit-web/<int:id>")
def edit_web(id):
    mahasiswa = Mahasiswa.query.get(id)

    if mahasiswa is None:
        return "Data tidak ditemukan"

    return render_template_string("""
    <html>
    <body>

        <h1>Edit Mahasiswa</h1>

        <form action="/update-web/{{ mahasiswa.id }}" method="POST">
            <input type="text" name="nama" value="{{ mahasiswa.nama }}"><br><br>
            <input type="text" name="nim" value="{{ mahasiswa.nim }}"><br><br>
            <input type="text" name="jurusan" value="{{ mahasiswa.jurusan }}"><br><br>
            <input type="number" name="angkatan" value="{{ mahasiswa.angkatan }}"><br><br>

            <button type="submit">Update</button>
        </form>

        <br>

        <a href="/">Kembali</a>

    </body>
    </html>
    """, mahasiswa=mahasiswa)


@app.route("/update-web/<int:id>", methods=["POST"])
def update_web(id):
    mahasiswa = Mahasiswa.query.get(id)

    if mahasiswa:
        mahasiswa.nama = request.form["nama"]
        mahasiswa.nim = request.form["nim"]
        mahasiswa.jurusan = request.form["jurusan"]
        mahasiswa.angkatan = request.form["angkatan"]

        db.session.commit()

    return redirect("/")


@app.route("/hapus-web/<int:id>")
def hapus_web(id):
    mahasiswa = Mahasiswa.query.get(id)

    if mahasiswa:
        db.session.delete(mahasiswa)
        db.session.commit()

    return redirect("/")


@app.route("/api/mahasiswa", methods=["GET"])
def get_mahasiswa():
    semua_mahasiswa = Mahasiswa.query.all()

    hasil = []
    for mhs in semua_mahasiswa:
        hasil.append({
            "id": mhs.id,
            "nama": mhs.nama,
            "nim": mhs.nim,
            "jurusan": mhs.jurusan,
            "angkatan": mhs.angkatan
        })

    return jsonify(hasil)


@app.route("/api/mahasiswa", methods=["POST"])
def tambah_mahasiswa():
    data = request.get_json()

    mahasiswa_baru = Mahasiswa(
        nama=data["nama"],
        nim=data["nim"],
        jurusan=data["jurusan"],
        angkatan=data["angkatan"]
    )

    db.session.add(mahasiswa_baru)
    db.session.commit()

    return jsonify({
        "message": "Data berhasil ditambahkan",
        "id": mahasiswa_baru.id
    })


@app.route("/api/mahasiswa/<int:id>", methods=["PUT"])
def update_mahasiswa(id):
    mahasiswa = Mahasiswa.query.get(id)

    if mahasiswa is None:
        return jsonify({"message": "Data tidak ditemukan"}), 404

    data = request.get_json()

    mahasiswa.nama = data["nama"]
    mahasiswa.nim = data["nim"]
    mahasiswa.jurusan = data["jurusan"]
    mahasiswa.angkatan = data["angkatan"]

    db.session.commit()

    return jsonify({"message": "Data berhasil diupdate"})


@app.route("/api/mahasiswa/<int:id>", methods=["DELETE"])
def hapus_mahasiswa(id):
    mahasiswa = Mahasiswa.query.get(id)

    if mahasiswa is None:
        return jsonify({"message": "Data tidak ditemukan"}), 404

    db.session.delete(mahasiswa)
    db.session.commit()

    return jsonify({"message": "Data berhasil dihapus"})


if __name__ == "__main__":
    print("SERVER BERJALAN")
    app.run(debug=True)

# =========================
# JALANKAN SERVER
# =========================
if __name__ == "__main__":

    print("SERVER BERJALAN")

    app.run(debug=True)