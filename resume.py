from flask import Flask, render_template_string, request

app = Flask(__name__)

template = """
<!DOCTYPE html>
<html>
<head>
    <title>Resume Designer</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
    <style>
        body { background: #f4f5f7; }
        .resume-preview {
            background: white;
            padding: 25px;
            border-radius: 12px;
            box-shadow: 0px 4px 12px rgba(0,0,0,0.1);
        }
        .header-name {
            font-size: 32px;
            font-weight: 700;
            color: #1a1a1a;
        }
        .section-title {
            font-weight: 600;
            font-size: 20px;
            border-bottom: 2px solid #444;
            margin-bottom: 8px;
            padding-bottom: 4px;
            color: #444;
        }
    </style>
</head>

<body>
<div class="container mt-4">
    <h2 class="text-center mb-3">Resume Designer</h2>
    <div class="row">

        <!-- FORM -->
        <div class="col-md-4">
            <div class="card shadow p-3">
                <h5>Fill Resume Details</h5>
                <form method="POST">

                    <label class="mt-2">Full Name</label>
                    <input name="name" class="form-control" required>

                    <label class="mt-2">Title / Profession</label>
                    <input name="title" class="form-control">

                    <label class="mt-2">Email</label>
                    <input name="email" class="form-control">

                    <label class="mt-2">Phone</label>
                    <input name="phone" class="form-control">

                    <label class="mt-2">Address</label>
                    <input name="address" class="form-control">

                    <label class="mt-2">Summary</label>
                    <textarea name="summary" class="form-control" rows="3"></textarea>

                    <label class="mt-2">Skills (comma separated)</label>
                    <input name="skills" class="form-control">

                    <label class="mt-2">Experience</label>
                    <textarea name="experience" class="form-control" rows="3"></textarea>

                    <label class="mt-2">Education</label>
                    <textarea name="education" class="form-control" rows="3"></textarea>

                    <button class="btn btn-primary w-100 mt-3">Generate Resume</button>
                </form>
            </div>
        </div>

        <!-- RESUME PREVIEW -->
        <div class="col-md-8">
            <div class="resume-preview">

                {% if data %}
                <div class="header-name">{{ data.name }}</div>
                <div>{{ data.title }}</div>
                <hr>

                <div>
                    <b>Email:</b> {{ data.email }} |
                    <b>Phone:</b> {{ data.phone }} |
                    <b>Address:</b> {{ data.address }}
                </div>

                <br>

                <div class="section-title">Professional Summary</div>
                <p>{{ data.summary }}</p>

                <div class="section-title">Skills</div>
                <ul>
                    {% for skill in data.skills %}
                        <li>{{ skill }}</li>
                    {% endfor %}
                </ul>

                <div class="section-title">Work Experience</div>
                <p>{{ data.experience }}</p>

                <div class="section-title">Education</div>
                <p>{{ data.education }}</p>

                {% else %}
                <h4 class="text-muted text-center">Resume Preview will appear here...</h4>
                {% endif %}

            </div>
        </div>

    </div>
</div>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        data = {
            "name": request.form.get("name"),
            "title": request.form.get("title"),
            "email": request.form.get("email"),
            "phone": request.form.get("phone"),
            "address": request.form.get("address"),
            "summary": request.form.get("summary"),
            "skills": [s.strip() for s in request.form.get("skills").split(",")],
            "experience": request.form.get("experience"),
            "education": request.form.get("education"),
        }
        return render_template_string(template, data=data)
    
    return render_template_string(template, data=None)

if __name__ == "__main__":
    app.run(debug=True)
