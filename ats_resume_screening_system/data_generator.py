import json
import random

def generate_resumes(count=210):
    roles = [
        "Software Engineer", "Data Scientist", "Project Manager", 
        "HR Specialist", "Marketing Manager", "DevOps Engineer", 
        "Frontend Developer", "Backend Developer", "Sales Executive",
        "Product Designer"
    ]
    
    technical_skills = ["Python", "Machine Learning", "NLP", "BERT", "SBERT", "PyTorch", "TensorFlow", "API", "SQL", "Docker", "Kubernetes"]
    soft_skills = ["Leadership", "Communication", "Agile", "Scrum", "Management", "Teamwork"]
    
    resumes = []
    
    for i in range(count):
        role = random.choice(roles)
        # Higher technical skill count for relevant roles
        if role in ["Software Engineer", "Data Scientist", "Backend Developer", "DevOps Engineer"]:
            skills = random.sample(technical_skills, random.randint(4, 8)) + random.sample(soft_skills, random.randint(1, 3))
        else:
            skills = random.sample(soft_skills, random.randint(4, 6)) + random.sample(technical_skills, random.randint(0, 2))
            
        # Ground truth label: 1 for relevant roles, 0 otherwise
        label = 1 if role in ["Software Engineer", "Data Scientist", "Backend Developer"] else 0
            
        resume = {
            "id": i + 1,
            "name": f"Candidate {i + 1}",
            "role": role,
            "experience_years": random.randint(1, 15),
            "skills": skills,
            "summary": f"A dedicated {role} with {random.randint(1, 15)} years of experience. Proficient in {', '.join(skills[:3])}.",
            "label": label
        }
        resumes.append(resume)
        
    with open('resumes_bulk.json', 'w') as f:
        json.dump(resumes, f, indent=4)
    
    print(f"Generated {count} resumes in 'resumes_bulk.json'")

if __name__ == "__main__":
    generate_resumes()
