from flask import Flask, render_template, request, redirect

app = Flask(__name__)

tasks = []

@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":
        task = request.form.get("task")

        if task:
            tasks.append(task)

        return redirect("/")

    return render_template("index.html", tasks=tasks)


@app.route("/delete/<int:index>", methods=["GET"])
def delete(index):
    tasks.pop(index)
    return redirect("/")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

from flask import Flask, render_template, request, redirect

app = Flask(__name__)

tasks = []

@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":
        task = request.form.get("task")

        if task:
            tasks.append(task)

        return redirect("/")

    return render_template("index.html", tasks=tasks)


@app.route("/delete/<int:index>", methods=["GET"])
def delete(index):
    tasks.pop(index)
    return redirect("/")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)


