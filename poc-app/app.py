from flask import Flask, jsonify, render_template_string
import os
import datetime
import socket

app = Flask(__name__)

APP_VERSION = os.getenv("APP_VERSION", "3.0.0")
ENVIRONMENT = os.getenv("ENVIRONMENT", "unknown")
FEATURES = {
    "dashboard": True,
    "notifications": True,
    "dark-mode": True,
    "ai-assistant": True,
}

PAGE_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>BSP PoC - {{ env }}</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body { font-family: 'Segoe UI', sans-serif; background: linear-gradient(135deg, #0a0a23 0%, #1a1a4e 100%); color: #fff; min-height: 100vh; display: flex; flex-direction: column; align-items: center; padding: 40px 20px; }
        .header { text-align: center; margin-bottom: 40px; }
        .header h1 { font-size: 2.8em; background: linear-gradient(135deg, #ff9900, #ff6600, #ff3366); -webkit-background-clip: text; -webkit-text-fill-color: transparent; margin-bottom: 8px; }
        .header .subtitle { color: #8888aa; font-size: 0.95em; }
        .header .env-badge { display: inline-block; padding: 6px 20px; border-radius: 20px; font-size: 0.85em; margin-top: 12px; font-weight: 600; letter-spacing: 1px; }
        .env-test { background: #ffc107; color: #000; }
        .env-production { background: #28a745; color: #fff; }
        .env-unknown { background: #6c757d; color: #fff; }
        .cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(320px, 1fr)); gap: 24px; max-width: 1000px; width: 100%; }
        .card { background: rgba(26, 26, 62, 0.8); border-radius: 16px; padding: 28px; border: 1px solid rgba(255, 153, 0, 0.2); backdrop-filter: blur(10px); transition: transform 0.2s, border-color 0.2s; }
        .card:hover { transform: translateY(-2px); border-color: rgba(255, 153, 0, 0.5); }
        .card h2 { color: #ff9900; font-size: 1.1em; margin-bottom: 16px; display: flex; align-items: center; gap: 8px; }
        .card .row { display: flex; justify-content: space-between; padding: 8px 0; border-bottom: 1px solid rgba(255, 255, 255, 0.05); font-size: 0.9em; }
        .card .row:last-child { border: none; }
        .card .label { color: #8888aa; }
        .feature-on { color: #28a745; font-weight: 600; }
        .feature-off { color: #dc3545; font-weight: 600; }
        .release-banner { background: linear-gradient(90deg, #ff9900, #ff6600); color: #000; padding: 8px 24px; border-radius: 8px; font-weight: 700; font-size: 0.85em; margin-bottom: 24px; letter-spacing: 0.5px; }
        .footer { margin-top: 40px; color: #555; font-size: 0.8em; }
    </style>
</head>
<body>
    <div class="release-banner">NEW RELEASE v{{ version }} deployed via CI/CD Pipeline</div>
    <div class="header">
        <h1>BSP PoC Demo App</h1>
        <div class="subtitle">3-Stage CI/CD: CodeCommit &rarr; ECS (Test) &rarr; EKS (Production)</div>
        <div class="env-badge env-{{ env }}">{{ env | upper }}</div>
    </div>
    <div class="cards">
        <div class="card">
            <h2>App Info</h2>
            <div class="row"><span class="label">Version</span><span>{{ version }}</span></div>
            <div class="row"><span class="label">Environment</span><span>{{ env }}</span></div>
            <div class="row"><span class="label">Hostname</span><span>{{ hostname }}</span></div>
            <div class="row"><span class="label">Deployed At</span><span>{{ timestamp }}</span></div>
            <div class="row"><span class="label">Pipeline</span><span>AWS CodePipeline</span></div>
        </div>
        <div class="card">
            <h2>Feature Flags</h2>
            {% for name, enabled in features.items() %}
            <div class="row">
                <span class="label">{{ name }}</span>
                <span class="{{ 'feature-on' if enabled else 'feature-off' }}">{{ 'ON' if enabled else 'OFF' }}</span>
            </div>
            {% endfor %}
        </div>
        <div class="card">
            <h2>Infrastructure</h2>
            <div class="row"><span class="label">Test</span><span>ECS Fargate + ALB</span></div>
            <div class="row"><span class="label">Production</span><span>EKS + NLB</span></div>
            <div class="row"><span class="label">Registry</span><span>Amazon ECR</span></div>
            <div class="row"><span class="label">Monitoring</span><span>CloudWatch</span></div>
            <div class="row"><span class="label">Security</span><span>cfn-nag + checkov</span></div>
        </div>
    </div>
    <div class="footer">Deployed via AWS CodePipeline | BSP PoC Demo</div>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(
        PAGE_TEMPLATE,
        version=APP_VERSION,
        env=ENVIRONMENT,
        hostname=socket.gethostname(),
        timestamp=datetime.datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S UTC"),
        features=FEATURES,
    )

@app.route("/health")
def health():
    return jsonify({"status": "healthy", "version": APP_VERSION}), 200

@app.route("/api/info")
def info():
    return jsonify({
        "version": APP_VERSION,
        "environment": ENVIRONMENT,
        "hostname": socket.gethostname(),
        "features": FEATURES,
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=80)
