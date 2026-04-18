import sys, os
sys.path.insert(0, os.path.abspath('.'))
from ml.predictor import CareerPredictor

p = CareerPredictor()

test_cases = [
    {
        "name": "ML/AI Profile",
        "input": {
            'Education Level': "Master's",
            'Specialization': 'Computer Science',
            'Skills': 'Python, Machine Learning, TensorFlow, Deep Learning, PyTorch, Statistics, NumPy, Pandas',
            'Certifications': 'No Certification',
            'CGPA/Percentage': 87.5
        }
    },
    {
        "name": "Web Developer Profile",
        "input": {
            'Education Level': "Bachelor's",
            'Specialization': 'Computer Science',
            'Skills': 'HTML, CSS, JavaScript, React, Node.js, Bootstrap, REST API',
            'Certifications': 'No Certification',
            'CGPA/Percentage': 75.0
        }
    },
    {
        "name": "Finance Profile",
        "input": {
            'Education Level': "Bachelor's",
            'Specialization': 'Finance',
            'Skills': 'Financial Analysis, Excel, Accounting, SQL, Economics',
            'Certifications': 'CFA Level 1',
            'CGPA/Percentage': 80.0
        }
    },
    {
        "name": "UI/UX Designer Profile",
        "input": {
            'Education Level': "Bachelor's",
            'Specialization': 'Arts',
            'Skills': 'Figma, Adobe XD, UI/UX, Wireframing, Prototyping, User Research, Canva',
            'Certifications': 'Adobe Certified',
            'CGPA/Percentage': 72.5
        }
    },
    {
        "name": "DevOps Profile",
        "input": {
            'Education Level': "Bachelor's",
            'Specialization': 'Computer Science',
            'Skills': 'Docker, Kubernetes, AWS, Linux, CI/CD, Jenkins, Terraform, Git',
            'Certifications': 'AWS Certified',
            'CGPA/Percentage': 82.5
        }
    },
    {
        "name": "Cybersecurity Profile",
        "input": {
            'Education Level': "Bachelor's",
            'Specialization': 'Computer Science',
            'Skills': 'Network Security, Ethical Hacking, Firewalls, CEH, Cryptography, Penetration Testing',
            'Certifications': 'CEH Certified',
            'CGPA/Percentage': 85.0
        }
    },
    {
        "name": "Mixed/Unclear Profile",
        "input": {
            'Education Level': "Bachelor's",
            'Specialization': 'Business',
            'Skills': 'Python, Excel, Communication, Leadership',
            'Certifications': 'No Certification',
            'CGPA/Percentage': 65.0
        }
    }
]

print("=" * 60)
print("CAREER PREDICTOR TEST RESULTS")
print("=" * 60)

for test in test_cases:
    result = p.predict(test["input"])
    print(f"\nTest: {test['name']}")
    print(f"  1st: {result['top_careers'][0]} ({result['confidence_scores'][0]:.1f}%)")
    print(f"  2nd: {result['top_careers'][1]} ({result['confidence_scores'][1]:.1f}%)")
    print(f"  3rd: {result['top_careers'][2]} ({result['confidence_scores'][2]:.1f}%)")
    top_score = result['confidence_scores'][0]
    if top_score >= 40:
        verdict = "GOOD - high confidence"
    elif top_score >= 20:
        verdict = "OK - medium confidence"
    else:
        verdict = "LOW - ambiguous profile"
    print(f"  Verdict: {verdict}")

print("\n" + "=" * 60)
