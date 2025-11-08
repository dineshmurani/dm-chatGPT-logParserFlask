from flask import Flask, render_template, request, redirect, url_for
import os
import re

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# Regular expression for parsing log lines
LOG_PATTERN = re.compile(r'(?P<timestamp>\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) - (?P<level>[A-Z]+) - (?P<message>.*)')

def parse_log(file_path):
    logs = []
    with open(file_path, 'r') as f:
        for line in f:
            match = LOG_PATTERN.match(line)
            if match:
                logs.append(match.groupdict())
    return logs

@app.route('/', methods=['GET', 'POST'])
def index():
    logs = None
    if request.method == 'POST':
        if 'logfile' not in request.files:
            return "No file part"
        file = request.files['logfile']
        if file.filename == '':
            return "No selected file"
        if file:
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
            file.save(filepath)
            logs = parse_log(filepath)
    return render_template('index.html', logs=logs)

if __name__ == '__main__':
    app.run(debug=True)
