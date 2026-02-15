# Importación de módulos de Flask-WTF y WTForms
from flask_wtf import FlaskForm
from wtforms import StringField, IntegerField, SelectField, SubmitField, PasswordField
from wtforms.validators import DataRequired, NumberRange, Length

# Definición del formulario AnimalForm
class AnimalForm(FlaskForm):

    # Campo nombre del animal (obligatorio)
    nombre = StringField(
        'Nombre del animal',
        validators=[DataRequired(message="El nombre es obligatorio")]
    )

    # Campo especie del animal (obligatorio)
    especie = StringField(
        'Especie',
        validators=[DataRequired(message="La especie es obligatoria")]
    )

    # Campo edad del animal (entero positivo)
    edad = IntegerField(
        'Edad',
        validators=[NumberRange(min=0, message="La edad debe ser un número positivo")]
    )

    # Campo tipo de animal (select)
    tipo = SelectField(
        'Tipo de animal',
        choices=[
            ('mamifero', 'Mamífero'),
            ('ave', 'Ave'),
            ('reptil', 'Reptil'),
            ('pez', 'Pez')
        ]
    )

    # Botón enviar
    submit = SubmitField('Guardar animal')

class RegisterForm(FlaskForm):
    username = StringField("Usuario", validators=[DataRequired(), Length(min=3)])
    password = PasswordField("Contraseña", validators=[DataRequired(), Length(min=4)])
    submit = SubmitField("Registrarse")


class LoginForm(FlaskForm):
    username = StringField("Usuario", validators=[DataRequired()])
    password = PasswordField("Contraseña", validators=[DataRequired()])
    submit = SubmitField("Iniciar sesión")