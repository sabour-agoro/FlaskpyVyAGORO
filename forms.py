from flask_wtf import FlaskForm
#importer les type de fichiers que nous désirons
from flask_wtf.file import FileField , FileAllowed
from flask_login import current_user
from wtforms import StringField, PasswordField, SubmitField , BooleanField , TextAreaField
from wtforms.validators import DataRequired, Length , Email, EqualTo , ValidationError 


class enregistrementForm(FlaskForm):
    Prenoms = StringField('Prenom', validators= [DataRequired(), Length(min =2 ,max = 20 )]) 
    Email = StringField('Email', validators= [DataRequired(), Email()])
    Mot_de_passe = PasswordField('Mot_de_passe', validators= [DataRequired()])
    Conf_Mot_de_passe = PasswordField('Conf_Mot_de_passe', validators= [DataRequired(), EqualTo('Mot_de_passe')])
    soumettre = SubmitField("S'enregistrer")
    
    def validate_Prenoms(self , Prenoms):
        from flaskblog.models  import User
        user = User.query.filter_by(Prenoms = Prenoms.data).first()
        if user:
            raise ValidationError('Cet nom existe déja . Veuillez choisir un nom différent ')
        
    def validate_Email(self , Email):
        from flaskblog.models  import User
        user = User.query.filter_by(Email =Email.data).first()
        if user:
            raise ValidationError('Cet Email existe déja . Veuillez choisir un Email différent')


class connexionForm(FlaskForm):
    Email = StringField('Email', validators= [DataRequired(), Email()])
    Mot_de_passe = PasswordField('Mot_de_passe', validators= [DataRequired()])
    remember = BooleanField('Se rappelez de moi')
    soumettre = SubmitField('Se connecter')


class updateCompteForm(FlaskForm):
    Prenoms = StringField("Nom d'utlisateur", validators= [DataRequired(), Length(min =2 ,max = 20 )]) 
    Email = StringField('Email', validators= [DataRequired(), Email()])
    soumettre = SubmitField("Mettre à jour")
    photo = FileField('Mettre à jour la photo de profil', validators = [FileAllowed(['jpg', 'png'], 'seuls les fichiers png ou jpg dont autorisés ')] )
    def validate_Prenoms(self , Prenoms):
        from flaskblog.models  import User
        if Prenoms.data != current_user.Prenoms:
            
            user = User.query.filter_by(Prenoms = Prenoms.data).first()
            if user:
                 raise ValidationError('Cet nom existe déja . Veuillez choisir un nom différent ')
        
    def validate_Email(self , Email):
        from flaskblog.models  import User
        if Email.data != current_user.Email:
            user = User.query.filter_by(Email =Email.data).first()
            if user:
                raise ValidationError('Cet Email existe déja . Veuillez choisir un Email différent')


class PostForm(FlaskForm):
    titre = StringField('Titre', validators=[DataRequired()])
    contenu = StringField('Contenu', validators=[DataRequired()])
    soumettre = SubmitField('Publier')
    
class RequestResetForm(FlaskForm):
    Email = StringField('Email', validators=[DataRequired(), Email()])
    soumettre = SubmitField('Demander la réinitialisation du mot de passe')

    def validate_Email(self, Email):
        from flaskblog.models import User
        user = User.query.filter_by(Email=Email.data).first()
        if user is None:
            raise ValidationError("Il n'y a pas de compte avec cet email. Vous devez vous enregistrer d'abord.")

class ResetPasswordForm(FlaskForm):
    Mot_de_passe = PasswordField('Mot de passe', validators=[DataRequired()])
    Conf_Mot_de_passe = PasswordField('Confirmer le mot de passe', validators=[DataRequired(), EqualTo('Mot_de_passe')])
    soumettre = SubmitField('Réinitialiser le mot de passe')