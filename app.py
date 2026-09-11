import os
from flask import Flask
from flask import render_template, flash, redirect, url_for, request, jsonify
app = Flask(__name__)

@app.route("/")
def main():
    return render_template('home.html')

@app.route("/website_info")
def website_info():
    return render_template('website_info.html')


@app.route("/work")
def work_experience():
    return render_template('work_experience.html')

@app.route("/classes/embedded_systems")
def embedded():
    return render_template('classes/ece2049.html')

@app.route("/classes/fabrication")
def fabricaton():
    return render_template('classes/fabrication.html')

@app.route("/classes/robotics")
def robotics():
    return render_template('classes/robotics.html')

@app.route("/classes/softeng")
def softeng():
    return render_template('classes/softeng.html')

@app.route("/classes/electrical")
def electrical():
    return render_template('classes/electrical.html')


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
