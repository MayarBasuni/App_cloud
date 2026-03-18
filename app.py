from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """

    \n Muhammed Gamal Maklad        -------- 
      Farag Rady -------- 
        Amr Abdelhady -------- 
        Menna Mahmoud -------- 
          Menna Abdelhamid -------- 
      Mayar Mohamed -------- 
        Dalia Ali  
"""
@app.route("/about")
def about():
    return "This is a test Flask app."

if __name__ == "__main__":
    app.run(debug=True)