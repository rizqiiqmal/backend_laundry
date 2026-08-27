from getpass import getpass

from werkzeug.security import generate_password_hash

from app import app, db
from app.model.user import User


with app.app_context():
    user = User.query.filter_by(name="iqmal").first()
    if user is None:
        raise SystemExit("Admin iqmal tidak ditemukan")

    password = getpass("Password baru admin: ")
    if not password:
        raise SystemExit("Password tidak boleh kosong")

    user.password = generate_password_hash(password)
    db.session.commit()
    print("PASSWORD_ADMIN_BERHASIL_DIUBAH")