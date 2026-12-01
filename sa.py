<!DOCTYPE html>
<html>
<head>
    <title>Phishing Website Detection</title>
    <style>
        body { font-family: Arial; text-align: center; background: #f0f2f5; padding: 50px; }
        .box { background: white; padding: 30px; border-radius: 15px; width: 500px; margin: auto; box-shadow: 0 0 15px #ccc; }
        input { width: 90%; padding: 12px; border-radius: 8px; border: 1px solid #ccc; }
        button { padding: 12px 25px; background: #007bff; color: white; border: none; border-radius: 8px; margin-top: 15px; cursor: pointer; }
        .safe { color: green; font-weight: bold; }
        .phish { color: red; font-weight: bold; }
    </style>
</head>
<body>
    <div class="box">
        <h2>🛡️ Phishing Website Detection System</h2>
        <p>Enter URL to Check if Safe or Phishing</p>
        <form method="POST">
            <input type="text" name="url" placeholder="https://example.com" required>
            <br>
            <button type="submit">Check Website</button>
        </form>
        {% if result %}
            <h3 class="{% if 'SAFE' in result %}safe{% else %}phish{% endif %}">{{ result }}</h3>
            <p>URL: {{ url }}</p>
            <ul style="text-align:left;">
            {% for r in reasons %}
                <li>{{ r }}</li>
            {% endfor %}
            </ul>
        {% endif %}
    </div>
</body>
</html>