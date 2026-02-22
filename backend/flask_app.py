from flask import Flask, request, jsonify

# Reuse analysis helpers from the FastAPI backend implementation
try:
    # When running from project root
    from backend.main import compute_features, score_paper, sentence_contributions
except Exception:
    # When the script is executed directly from the backend/ folder
    from main import compute_features, score_paper, sentence_contributions

app = Flask(__name__)


@app.route('/health', methods=['GET'])
def health():
    return jsonify({"status": "ok"})


@app.route('/analyze', methods=['POST'])
def analyze():
    try:
        payload = request.get_json(force=True)
    except Exception:
        return jsonify({"detail": "Invalid JSON"}), 400

    text = (payload or {}).get('text', '')
    if not text or len(text.strip()) < 20:
        return jsonify({"detail": "Text too short. Provide at least 20 characters."}), 400

    features, sentences, words, sentence_sentiments = compute_features(text)
    scores = score_paper(features)
    contribs = sentence_contributions(sentences, features)
    top_flagged = contribs[:5]

    resp = {
        'composite': scores['composite'],
        'language': scores['language'],
        'coherence': scores['coherence'],
        'reasoning': scores['reasoning'],
        'diagnostics': features,
        'top_flagged_sentences': top_flagged,
        'sentiment_analysis': sentence_sentiments
    }
    return jsonify(resp)


if __name__ == '__main__':
    # Run standalone Flask server on the same port used for uvicorn in repo docs
    app.run(host='127.0.0.1', port=8000)
