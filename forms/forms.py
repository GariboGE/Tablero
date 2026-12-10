from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, DateField, FileField
from wtforms.validators import DataRequired


class LoginForm(FlaskForm):
    username = StringField('Usuario', validators=[DataRequired()])
    password = PasswordField('Contraseña', validators=[DataRequired()])


class CSVForm(FlaskForm):
    csv = FileField('Archivo .csv', validators=[DataRequired()], render_kw={"accept": ".csv"})


class EmptyForm(FlaskForm):
    pass
