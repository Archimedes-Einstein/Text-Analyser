from lexicalrichness import LexicalRichness

from flask import Flask, render_template, url_for, request
from werkzeug.utils import redirect

from form import TextAnalyser
from flask_bootstrap import Bootstrap5
from dotenv import load_dotenv
import os
bootstrap = Bootstrap5()
app = Flask(__name__)
bootstrap.init_app(app)
load_dotenv()
app.config["SECRET_KEY"] = os.getenv("SECRET_KEY")
@app.route("/")
def home():
    return render_template('index.html')

@app.route("/about")
def about():
    return render_template('about.html')
@app.route("/text-analyser", methods=['POST','GET'])
def text_analyser():
    form = TextAnalyser()
    if form.validate_on_submit():
        text = form.text.data
        return redirect(url_for('result',text=text))
    return render_template('text-analyser.html',form=form)
@app.route('/result')
def result():
    text = request.args.get('text')
    lex = LexicalRichness(text)
    word_count = len(text.split())
    number_of_chars = len(text)
    max_count = 0
    max_word = ''
    word_list = text.split()
    for word in word_list:
        if word_list.count(word) > max_count:
            max_count = word_list.count(word)
            max_word = word

    lexical_density = round(lex.ttr * 100,1)
    return render_template("result.html",word_count=word_count,number_of_chars=number_of_chars,max_word=max_word,
                           lexical_density=lexical_density)
if __name__ == "__main__":
    app.run(debug=True)