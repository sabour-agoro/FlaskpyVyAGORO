from datetime import datetime
from itsdangerous import URLSafeTimedSerializer as serializer
from flaskblog import db , login_manager, app
from flask_login import UserMixin

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

#modele utilisateur
class  User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key = True)
    Prenoms = db.Column(db.String(20), unique = True, nullable = False)
    Email= db.Column(db.String(120), unique = True, nullable = False)
    image_file = db.Column(db.String(20), nullable = False , default = 'default.jpg')
    Mot_de_passe = db.Column(db.String(60), nullable = False )
    posts = db.relationship('Post',  backref = 'auteur' , lazy = True)
# pour générer un token sécurisé de réinitialisation de mot de passe
    def get_reset_token(self, expires_sec = 1800):
        s = serializer(app.config['SECRET_KEY'] , expires_sec)
        return s.dumps({'user_id': self.id}, salt=app.config['SECURITY_PASSWORD_SALT'])
    @staticmethod
    def verifie_reset_token(token, expires_sec=1800):
        s = serializer(app.config['SECRET_KEY'])
        try:
            data = s.loads(token, salt=app.config['SECURITY_PASSWORD_SALT'], max_age=expires_sec)
            user_id = data['user_id']
        except:
            return None
        return User.query.get(user_id)

    def __repr__(self):
        return f"user('{self.Prenoms}' ,'{self.Mot_de_passe}' ,'{self.Email}' ,'{self.image_file}')"


class Post(db.Model):
    id = db.Column(db.Integer, primary_key = True)
    titre = db.Column(db.String(100), nullable = False)
    date_publication = db.Column(db.DateTime, nullable = False, default = datetime.utcnow)
    contenu = db.Column(db.Text, nullable = False)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id') , nullable = False)

    def __repr__(self):
        return f"Post('{self.titre}' ,'{self.date_publication}')"
