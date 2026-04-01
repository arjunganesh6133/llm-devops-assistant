import requests
import json

BASE_URL = "http://localhost:8000"

# Sample fake build log to test with
SAMPLE_LOG = """
Started by user admin
Running in Durably-resumed mode
[Pipeline] Start of Pipeline
[Pipeline] stage
[Pipeline] { (Build) }
[Pipeline] sh
+ mvn clean install
[INFO] Scanning for projects...
[ERROR] Failed to execute goal on project my-app:
Could not resolve dependencies for project com.example:my-app:jar:1.0
Artifact 'org.springframework.boot:spring-boot-starter:jar:3.2.0'
not found in repository central (https://repo.maven.apache.org/maven2)
[ERROR] -> [Help 1]
[Pipeline] End of Pipeline
ERROR: script returned exit code 1
Finished: FAILURE
"""

def test_health():
    response = requests.get(f"{BASE_URL}/health")
    print("Health check:", response.json())

def test_analyze():
    payload = {
        "log": SAMPLE_LOG,
        "job_name": "my-app-pipeline"
    }
    response = requests.post(
        f"{BASE_URL}/analyze",
        headers={"Content-Type": "application/json"},
        data=json.dumps(payload)
    )
    result = response.json()
    print("\n=== LLM ANALYSIS RESULT ===")
    print(f"Job: {result['job_name']}")
    print(f"Model: {result['model_used']}")
    print(f"\n{result['summary']}")
    print("===========================")

if __name__ == "__main__":
    test_health()
    test_analyze()