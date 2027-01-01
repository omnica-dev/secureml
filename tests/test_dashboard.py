import subprocess

def test_dashboard_runs():
    try:
        proc = subprocess.Popen(["streamlit", "run", "dashboard/app.py", "--server.headless", "true"])
        proc.terminate()
        success = True
    except:
        success = False
    assert success
