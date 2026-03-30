from flask import Flask, render_template, request
from model import train_model

app = Flask(__name__)

# Train model once
model = train_model()

@app.route('/')
def home():
    return render_template('index.html')


@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = [[
            int(request.form['eye_contact']),
            int(request.form['mobile_usage']),
            int(request.form['note_taking']),
            int(request.form['attendance_percentage']),
            int(request.form['speaking_in_class']),
            int(request.form['yawn_count']),
            int(request.form['head_down']),
            int(request.form['distraction_level']),
            int(request.form['sleep_hours']),
            int(request.form['focus_score'])
        ]]

        prediction = model.predict(data)
        probability = model.predict_proba(data)

        score = round(probability[0][1] * 100, 2)

        if score >= 75:
            level = "Highly Attentive"
        elif score >= 50:
            level = "Moderately Attentive"
        else:
            level = "Low Attention"

        result = f"Attention Score: {score}% ({level})"

        return render_template('index.html', prediction_text=result)

    except Exception as e:
        return render_template('index.html', prediction_text=f"Error: {str(e)}")


if __name__ == '__main__':
    app.run(debug=True)