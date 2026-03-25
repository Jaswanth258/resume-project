import os
import time
import pandas as pd
from scorer import ResumeScorer
import json

def main():
    start_time = time.time()
    jd_file = 'job_description.txt'
    json_file = 'resumes_bulk.json'
    
    if not os.path.exists(jd_file) or not os.path.exists(json_file):
        print("Required files missing.")
        return

    # Load Scorer
    print("Loading Scorer...")
    scorer = ResumeScorer()

    # Load JD
    with open(jd_file, 'r') as f:
        job_description = f.read()

    # Load JSON Resumes
    with open(json_file, 'r') as f:
        resumes = json.load(f)

    results = []
    print(f"Processing {len(resumes)} mock resumes...")
    
    for item in resumes:
        text = f"Role: {item['role']}\nSkills: {', '.join(item['skills'])}\nSummary: {item['summary']}"
        score = scorer.get_similarity_score(job_description, text)
        explanation = scorer.get_explanation(job_description, text)
        
        results.append({
            "Candidate ID": item['id'],
            "Role": item['role'],
            "Similarity Score": round(score * 100, 2),
            "Matched Skills": ", ".join(explanation['matched_skills']),
            "AI Verdict": explanation['recommendation'],
            "Label": item.get('label', 0)
        })

    df = pd.DataFrame(results)
    
    # ML Evaluation: Train/Test Split
    from sklearn.model_selection import train_test_split
    from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
    
    # We define a "Predicted Label" based on a score threshold (e.g., > 60%)
    df['Predicted Label'] = (df['Similarity Score'] > 60).astype(int)
    
    train_df, test_df = train_test_split(df, test_size=0.2, random_state=42)
    
    metrics = {
        "train_size": len(train_df),
        "test_size": len(test_df),
        "accuracy": round(accuracy_score(test_df['Label'], test_df['Predicted Label']), 4),
        "precision": round(precision_score(test_df['Label'], test_df['Predicted Label']), 4),
        "recall": round(recall_score(test_df['Label'], test_df['Predicted Label']), 4),
        "f1_score": round(f1_score(test_df['Label'], test_df['Predicted Label']), 4)
    }

    with open('evaluation_results.json', 'w') as f:
        json.dump(metrics, f, indent=4)

    # Rank and Save
    df = df.sort_values(by="Similarity Score", ascending=False)
    
    print("\n--- Top 10 Bulk Rankings ---")
    print(df.head(10)[['Candidate ID', 'Role', 'Similarity Score', 'AI Verdict']].to_string(index=False))
    
    df.to_csv('bulk_rankings.csv', index=False)
    
    end_time = time.time()
    total_time = end_time - start_time
    print("\n" + "="*50)
    print("PERFORMANCE METRICS")
    print("="*50)
    print(f"Total Processed: {len(resumes)}")
    print(f"Total Time: {total_time:.2f}s")
    print(f"Throughput: {(len(resumes)/total_time):.2f} rec/sec")
    print("="*50)
    
    print("\nBulk rankings saved to 'bulk_rankings.csv'.")

if __name__ == "__main__":
    main()
