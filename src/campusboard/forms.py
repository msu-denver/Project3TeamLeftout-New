from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, TextAreaField
from wtforms.validators import DataRequired, Email, Length, ValidationError

class CommentForm(FlaskForm):
    """Form for creating a comment."""

    content = TextAreaField(
        "Content",
        filters=[lambda s: s.strip() if s else s],
        validators=[
            DataRequired(message="Content is required."),
            Length(min=1, max=1000, message="Content must be between 1 and 1000 characters."),],
            render_kw={"rows": 3, "cols": 50, "placeholder": "Write your comment here..."}
    )
    submit = SubmitField("Submit")
