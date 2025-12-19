from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import instaloader

app = Flask(__name__)
CORS(app)

# Ye naya part hai: Jab koi website khole to HTML dikhana
@app.route('/')
def home():
    return render_template('index.html')

@app.route('/download', methods=['GET'])
def download():
    link = request.args.get('url')
    if not link:
        return jsonify({"error": "No link found"}), 400

    try:
        loader = instaloader.Instaloader()
        # Link se shortcode nikalna
        if "/reel/" in link:
            code = link.split("/reel/")[1].split("/")[0]
        elif "/p/" in link:
            code = link.split("/p/")[1].split("/")[0]
        else:
            return jsonify({"error": "Bad Link"}), 400

        post = instaloader.Post.from_shortcode(loader.context, code)

        return jsonify({
            "video_url": post.video_url,
            "image_url": post.url,
            "is_video": post.is_video
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run()