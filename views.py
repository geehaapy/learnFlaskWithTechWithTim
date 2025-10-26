from flask import Blueprint, render_template, request, jsonify, redirect, url_for


main_views = Blueprint(__name__, "main_views")

@main_views.route("/")
def home():
    return "HELLO WORLD!!!"

@main_views.route("/hello-json")
def hello_json():
    return jsonify({"name" : "Please enter your name using get or slash method before visiting this page!"})

@main_views.route("/hello/<username>")
def hello_slash(username):
    return render_template("hello-slash.html", name=username.title())

@main_views.route("/hello")
def hello_get():
    try:
        return render_template("hello-get.html", name=request.args.get("name").title())
    except:
        return redirect(url_for("views.hello_json"))

@main_views.route("/redirect")
def redirect_page():
    return redirect(url_for("views.hello_json"))
