import os
from datetime import datetime, timezone

from flask import Flask, flash, jsonify, redirect, render_template, request, url_for

app = Flask(__name__)

app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-only-change-me')

messages = []

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name = request.form.get('name', "").strip()
        message = request.form.get('message', "").strip()

        if not name or message:
            flash('Please fill all required fields.', 'error')

        messages.append({
            "name": name[:100],
            "message": message[:1000],
            "time": datetime.now(timezone.utc).strftime("%Y-%m-%d $H:%M UTC"),
        })
        flash(f'Thank you {name}! for your message.', 'success')
    return render_template('contact.html', recent=list(reversed(messages[-5:])))


@app.route("/api/health")
def health():
    return jsonify(status="ok", time=datetime.now(timezone.utc).isoformat())

@app.errorhandler(404)
def not_found(error):
    return render_template('404.html'), 404


if __name__ == '__main__':
    app.run(debug=True )
