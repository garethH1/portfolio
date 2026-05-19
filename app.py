import os
from flask import Flask
from flask import render_template, flash, redirect, url_for, request, jsonify
app = Flask(__name__)

@app.route("/")
def main():
    return render_template('home.html')

@app.route("/website_info")
def project1():
    return render_template('website_info.html')


@app.route("/heidelberg")
def project1():
    return render_template('heidelberg.html')

@app.route("/embedded_systems")
def project1():
    return render_template('classes/ece2049.html')

@app.route("/fabrication")
def project1():
    return render_template('classes/fabrication.html')

@app.route("/robotics")
def project1():
    return render_template('robotics.html')

@app.route("/softeng")
def project1():
    return render_template('softeng.html')


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
