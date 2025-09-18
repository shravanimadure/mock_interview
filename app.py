from flask import Flask, render_template, request
import speech_recognition as sr

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    # Get audio file from form
    file = request.files['audio']
    
    recognizer = sr.Recognizer()
    with sr.AudioFile(file) as source:
        audio = recognizer.record(source)
    try:
        text = recognizer.recognize_google(audio)
    except:
        text = "Could not recognize speech"

    return render_template('result.html', transcript=text)

if __name__ == '__main__':
    app.run(debug=True)


