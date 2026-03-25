import os
import time
import pandas as pd
from extractor import extract_text
from scorer import ResumeScorer

def main():
    start_time = time.time()
    # Configuration
    resume_dir = 'resumes'
    jd_file = 'job_description.txt'
    
    if not os.path.exists(jd_file):
        print(f"Error: Job description file '{jd_file}' not found.")
        return

    # Initialize Scorer
    print("Loading SBERT model...")
    scorer = ResumeScorer()

    # Load Job Description
    with open(jd_file, 'r', encoding='utf-8') as f:
        job_description = f.read()

    # Process Resumes
    resume_files = [f for f in os.listdir(resume_dir) if os.path.isfile(os.path.join(resume_dir, f))]
    results = []

    print(f"Processing {len(resume_files)} resumes...")
    for filename in resume_files:
        filepath = os.path.join(resume_dir, filename)
        text = extract_text(filepath)
        
        if text.strip():
            score = scorer.get_similarity_score(job_description, text)
            results.append({
                'Filename': filename,
                'Similarity Score': round(score * 100, 2)
            })
        else:
            print(f"Warning: Could not extract text from {filename}")

    # Rank and Display Results
    if results:
        df = pd.DataFrame(results)
        df = df.sort_values(by='Similarity Score', ascending=False)
        
        print("\n" + "="*50)
        print("CANDIDATE RANKINGS (with Explainable AI)")
        print("="*50)
        
        for _, row in df.iterrows():
            filename = row['Filename']
            score = row['Similarity Score']
            
            # Get explanation
            text = extract_text(os.path.join(resume_dir, filename))
            explanation = scorer.get_explanation(job_description, text)
            
            print(f"\n📄 Candidate: {filename}")
            print(f"⭐ Similarity Score: {score}%")
            print(f"🔍 Matched Skills: {', '.join(explanation['matched_skills']) if explanation['matched_skills'] else 'None identified'}")
            print(f"💡 AI Verdict: {explanation['recommendation']}")
            print("-" * 30)

        # Save results to CSV (including XAI data)
        df.to_csv('rankings.csv', index=False)
        
        end_time = time.time()
        total_time = end_time - start_time
        print("\n" + "="*50)
        print("PERFORMANCE METRICS")
        print("="*50)
        print(f"Total Resumes Processed: {len(resume_files)}")
        print(f"Total Processing Time: {total_time:.2f} seconds")
        print(f"Average Latency: {(total_time/len(resume_files)):.2f}s per resume")
        print(f"System Throughput: {(len(resume_files)/total_time):.2f} resumes/sec")
        print("="*50)
        
        print("\nRankings saved to 'rankings.csv'.")
    else:
        print("No resumes processed successfully.")

if __name__ == "__main__":
    main()
