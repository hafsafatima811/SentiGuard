
from flask import Flask, request, render_template_string
from detoxify import Detoxify
from textblob import TextBlob

app = Flask(__name__)
model = Detoxify('original')

def get_positive_scores(comment):
    blob = TextBlob(comment)
    polarity = blob.sentiment.polarity

    parts = comment.replace('but', '|').replace('however', '|').replace('although', '|').split('|')
    
    max_polarity = polarity
    for part in parts:
        part_polarity = TextBlob(part.strip()).sentiment.polarity
        if part_polarity > max_polarity:
            max_polarity = part_polarity

    polarity = max_polarity

    if polarity > 0:
        praising     = min(polarity * 1.2, 1.0)
        supportive   = min(polarity * 0.9, 1.0)
        constructive = min(polarity * 0.7, 1.0)
        neutral      = max(1 - polarity, 0)
    else:
        praising = supportive = constructive = neutral = 0.0

    return {
        'Praising':     round(praising, 3),
        'Supportive':   round(supportive, 3),
        'Constructive': round(constructive, 3),
        'Neutral':      round(neutral, 3),
    }

HTML = '''
<!DOCTYPE html>
<html>
<head>
    <title>Comment Sentiment Detector</title>
    <style>
        body { font-family: Arial; max-width: 960px; margin: 50px auto; background: #f0f0f0; padding: 20px; }
        h1 { text-align: center; font-size: 32px; color: #333; }
        p.sub { text-align: center; color: #555; }
        textarea { width: 100%; padding: 15px; font-size: 16px; border-radius: 8px; border: 2px solid #ccc; box-sizing: border-box; }
        button.submit-btn { background: #333; color: white; padding: 12px 30px; font-size: 16px; border: none; border-radius: 8px; cursor: pointer; width: 100%; margin-top: 10px; }
        button.submit-btn:hover { background: #555; }

        .examples { display: flex; gap: 10px; margin: 20px 0; flex-wrap: wrap; }
        .example-box { flex: 1; padding: 12px; border-radius: 8px; cursor: pointer; text-align: center; font-size: 14px; font-weight: bold; border: none; min-width: 180px; }
        .toxic-ex    { background: #ffebee; color: #d32f2f; border: 2px solid #d32f2f; }
        .positive-ex { background: #e8f5e9; color: #2e7d32; border: 2px solid #2e7d32; }
        .mixed-ex    { background: #fff8e1; color: #f57f17; border: 2px solid #f57f17; }

        .sections { display: flex; gap: 20px; margin-top: 20px; flex-wrap: wrap; }
        .section { flex: 1; background: white; padding: 20px; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1); min-width: 280px; }

        .section-title { font-size: 18px; font-weight: bold; margin-bottom: 16px; padding: 10px 14px; border-radius: 6px; text-align: center; }
        .positive-title { background: #e8f5e9; color: #2e7d32; }
        .negative-title { background: #ffebee; color: #d32f2f; }

        .bar-container { margin: 10px 0; display: flex; align-items: center; gap: 10px; }
        .label { font-weight: bold; width: 160px; font-size: 14px; color: #333; }
        .bar-bg { background: #eee; border-radius: 4px; flex: 1; height: 22px; }
        .bar { height: 22px; border-radius: 4px; }
        .score { font-weight: bold; font-size: 14px; width: 50px; text-align: right; }

        .verdict { text-align: center; font-size: 20px; padding: 14px; border-radius: 8px; margin-top: 16px; font-weight: bold; }
        .verdict-toxic    { background: #ffebee; color: #d32f2f; }
        .verdict-positive { background: #e8f5e9; color: #2e7d32; }
        .verdict-mixed    { background: #fff8e1; color: #f57f17; }

        h2.result-heading { text-align: center; color: #333; font-size: 18px; margin-top: 20px; }
    </style>
</head>
<body>
    <h1>💬 Comment Sentiment Detector</h1>
    <p class="sub">Detects positive and negative sentiment in any comment.</p>

    <div class="examples">
        <button class="example-box positive-ex" onclick="document.querySelector('textarea').value='You are doing an amazing job, keep it up!'">
            😊 Positive<br><small>"You are doing an amazing job!"</small>
        </button>
        <button class="example-box positive-ex" onclick="document.querySelector('textarea').value='Thank you so much, this really helped me!'">
            🌟 Kind<br><small>"Thank you, this really helped!"</small>
        </button>
        <button class="example-box toxic-ex" onclick="document.querySelector('textarea').value='You are so stupid and worthless, I hate you!'">
            😠 Toxic<br><small>"You are so stupid and worthless!"</small>
        </button>
        <button class="example-box toxic-ex" onclick="document.querySelector('textarea').value='I will hurt you if you do not stop!'">
            ⚠️ Threat<br><small>"I will hurt you!"</small>
        </button>
        <button class="example-box mixed-ex" onclick="document.querySelector('textarea').value='I like your work but you are really annoying!'">
            🔀 Mixed<br><small>"I like your work but you are annoying!"</small>
        </button>
        <button class="example-box mixed-ex" onclick="document.querySelector('textarea').value='Good post but some people here are complete idiots!'">
            🔀 Mixed<br><small>"Good post but people here are idiots!"</small>
        </button>
    </div>

    <form method="POST">
        <textarea name="comment" rows="8" placeholder="Type any comment here or click an example above...">{{ comment }}</textarea>
        <button type="submit" class="submit-btn">🔍 Analyze Comment</button>
    </form>

    {% if comment %}
    <h2 class="result-heading">Results for: <i>"{{ comment }}"</i></h2>

    {% if verdict == 'mixed' %}
        <div class="verdict verdict-mixed">🔀 This comment is MIXED — contains both positive and negative!</div>
    {% elif verdict == 'positive' %}
        <div class="verdict verdict-positive">✅ This comment is POSITIVE!</div>
    {% else %}
        <div class="verdict verdict-toxic">❌ This comment is NEGATIVE / TOXIC!</div>
    {% endif %}

    <div class="sections">

        {% if show_positive %}
        <div class="section">
            <div class="section-title positive-title">😊 Positive Sentiment</div>
            {% for key, value in positive_scores.items() %}
            <div class="bar-container">
                <span class="label">{{ key }}</span>
                <div class="bar-bg">
                    <div class="bar" style="width: {{ [value * 100, 100] | min }}%; background: #4caf50;"></div>
                </div>
                <span class="score" style="color: green;">{{ "%.1f"|format(value * 100) }}%</span>
            </div>
            {% endfor %}
        </div>
        {% endif %}

        {% if show_negative %}
        <div class="section">
            <div class="section-title negative-title">⚠️ Negative Sentiment</div>
            {% for key, value in results.items() %}
            <div class="bar-container">
                <span class="label">{{ key.replace('_', ' ').title() }}</span>
                <div class="bar-bg">
                    <div class="bar" style="width: {{ [value * 100, 100] | min }}%; background: #d32f2f;"></div>
                </div>
                <span class="score" style="color: red;">{{ "%.1f"|format(value * 100) }}%</span>
            </div>
            {% endfor %}
        </div>
        {% endif %}

    </div>
    {% endif %}

</body>
</html>
'''

@app.route('/', methods=['GET', 'POST'])
def index():
    results         = None
    positive_scores = None
    comment         = ''
    verdict         = None
    show_positive   = False
    show_negative   = False

    if request.method == 'POST':
        comment         = request.form['comment']
        results         = model.predict(comment)
        positive_scores = get_positive_scores(comment)

        toxic_score     = results['toxicity']
        is_toxic        = toxic_score > 0.5
        is_positive     = False

        parts = comment.replace('but', '|').replace('however', '|').replace('although', '|').split('|')
        for part in parts:
            if TextBlob(part.strip()).sentiment.polarity > 0:
                is_positive = True
                break

        if is_positive and is_toxic:
            verdict       = 'mixed'
            show_positive = True
            show_negative = True
        elif is_positive:
            verdict       = 'positive'
            show_positive = True
            show_negative = False
        else:
            verdict       = 'negative'
            show_positive = False
            show_negative = True

    return render_template_string(HTML,
        results         = results,
        positive_scores = positive_scores,
        comment         = comment,
        verdict         = verdict,
        show_positive   = show_positive,
        show_negative   = show_negative
    )

if __name__ == '__main__':
    import webbrowser
    webbrowser.open('http://localhost:5000')
    app.run(debug=False)