from flask import Flask, render_template

'''
It create an instance of the Flask task,
which will be your (web server Gateway Interface) application.

'''

### WSGI Application
app=Flask(__name__)

@app.route("/")
def welcome():
    # return "welcome to this Flask course. This should be an amazing course"
    return "<html><H1>welcome to this Flask course. This should be an amazing course</H1><html>"

@app.route("/index")
def index():
    # return "welcome to index page"
    return render_template('index.html')

if __name__ == "__main__":
    app.run(debug=True)