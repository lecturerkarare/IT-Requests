from flask_wtf import FlaskForm
from wtforms import StringField, SelectField, TextAreaField, SubmitField, PasswordField
from wtforms.validators import DataRequired, Length

# Form for submitting IT requests
class RequestForm(FlaskForm):
    name = StringField("Name", validators=[DataRequired(), Length(max=100)])
    department = StringField("Department", validators=[DataRequired(), Length(max=100)])
    category = SelectField(
        "Issue Category",
        choices=[
            ("password_reset", "Password Reset"),
            ("printer_issue", "Printer Issue"),
            ("software_install", "Software Installation"),
            ("network_issue", "Network Issue"),
            ("other", "Other"),
        ],
        validators=[DataRequired()],
    )
    description = TextAreaField("Description", validators=[DataRequired()])
    submit = SubmitField("Submit Request")


# Simple login form for admin access
class LoginForm(FlaskForm):
    username = StringField("Username", validators=[DataRequired()])
    password = PasswordField("Password", validators=[DataRequired()])
    submit = SubmitField("Login")
