import subprocess

def run_report(name):
    # builds the nightly report
    return subprocess.run("report " + name, shell=True)
