from flask import Flask, render_template_string

app = Flask(__name__)

@app.route('/')
def home():
    gif_url = "https://media2.giphy.com/media/v1.Y2lkPTc5MGI3NjExb3dnaTg5bHEyZm5sYm5ib2w3OGNwMDFhejA4end1bXl2bTBqNzVzMiZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/i39X0L7rJzioPwiZFB/giphy.gif"  # Replace with your GIF URL
    youtube_url = "https://www.youtube.com/watch?v=yKNxeF4KMsY&list=RDyKNxeF4KMsY&start_radio=1"  # Replace with your YouTube link

    return render_template_string(f'''
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8" />
        <meta name="viewport" content="width=device-width, initial-scale=1" />
        <title>Show GIF and YouTube Button</title>
        <style>
          body {{
            background-color: #f0e6f7;
            display: flex;
            flex-direction: column;
            justify-content: center;
            align-items: center;
            height: 100vh;
            margin: 0;
            font-family: Arial, sans-serif;
            text-align: center;
          }}
          button {{
            padding: 15px 30px;
            font-size: 1.2rem;
            cursor: pointer;
            border-radius: 10px;
            border: none;
            background-color: #4b2c83;
            color: white;
            box-shadow: 0 4px 8px rgba(0,0,0,0.2);
            transition: background-color 0.3s ease;
            margin: 10px 0;
          }}
          button:hover {{
            background-color: #341d5c;
          }}
          #gif-container {{
            margin-top: 30px;
            display: none;
          }}
          #gif-container img {{
            width: 320px;
            border-radius: 15px;
            box-shadow: 0px 4px 10px rgba(0,0,0,0.1);
          }}
          #youtube-button {{
            display: none;
            margin-top: 20px;
            text-decoration: none;
          }}
        </style>
        <script>
          function showGif() {{
            document.getElementById('gif-container').style.display = 'block';
            document.getElementById('show-button').style.display = 'none';
            document.getElementById('youtube-button').style.display = 'inline-block';
          }}
        </script>
    </head>
    <body>
        <button id="show-button" onclick="showGif()">Press me with love</button>
        <div id="gif-container">
          <img src="{gif_url}" alt="GIF" />
        </div>
        <a id="youtube-button" href="{youtube_url}" target="_blank" rel="noopener noreferrer">
          <button>Mellow Yellow(Click me!)</button>
        </a>
    </body>
    </html>
    ''')

if __name__ == '__main__':
    app.run()

