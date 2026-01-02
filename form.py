from  flask_wtf import FlaskForm
from wtforms import SubmitField,TextAreaField
from flask_ckeditor import CKEditorField
from wtforms.validators import DataRequired


class TextAnalyser(FlaskForm):
    text = TextAreaField('Input Your Text:',[DataRequired()],render_kw={'style':"height:800px;width: 60%;"})
    submit = SubmitField("Proceed")