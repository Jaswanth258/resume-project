import pandas as pd
import json
import os

def generate_html(csv_file='bulk_rankings.csv', output_file='dashboard.html'):
    if not os.path.exists(csv_file):
        print(f"Error: {csv_file} not found. Please run bulk_test.py first.")
        return

    df = pd.read_csv(csv_file)
    data_json = df.to_json(orient='records')
    
    # Calculate some quick stats
    total_candidates = len(df)
    avg_score = round(df['Similarity Score'].mean(), 2)
    top_score = df['Similarity Score'].max()

    # Load evaluation metrics
    eval_metrics = {}
    if os.path.exists('evaluation_results.json'):
        with open('evaluation_results.json', 'r') as f:
            eval_metrics = json.load(f)
    
    eval_json = json.dumps(eval_metrics)

    html_content = f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>ATS Intelligence Dashboard</title>
    <link href="https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;800&display=swap" rel="stylesheet">
    <style>
        :root {{
            --primary: #6366f1;
            --secondary: #a855f7;
            --bg: #0f172a;
            --card-bg: rgba(30, 41, 59, 0.7);
            --text: #f8fafc;
            --text-muted: #94a3b8;
            --accent: #22d3ee;
        }}

        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
            font-family: 'Outfit', sans-serif;
        }}

        body {{
            background-color: var(--bg);
            color: var(--text);
            padding: 2rem;
            background-image: radial-gradient(circle at 0% 0%, rgba(99, 102, 241, 0.15) 0, transparent 50%),
                              radial-gradient(circle at 100% 100%, rgba(168, 85, 247, 0.15) 0, transparent 50%);
            min-height: 100vh;
        }}

        .container {{
            max-width: 1200px;
            margin: 0 auto;
        }}

        header {{
            text-align: center;
            margin-bottom: 3rem;
        }}

        h1 {{
            font-size: 3rem;
            font-weight: 800;
            background: linear-gradient(to right, var(--primary), var(--accent));
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            margin-bottom: 0.5rem;
        }}

        .section-title {{
            font-size: 1.5rem;
            font-weight: 600;
            margin: 2rem 0 1rem;
            color: var(--accent);
            display: flex;
            align-items: center;
            gap: 0.5rem;
        }}

        .section-title::after {{
            content: '';
            flex: 1;
            height: 1px;
            background: rgba(255,255,255,0.1);
        }}

        .stats-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 1.5rem;
            margin-bottom: 2rem;
        }}

        .stat-card {{
            background: var(--card-bg);
            padding: 1.5rem;
            border-radius: 1rem;
            border: 1px solid rgba(255,255,255,0.1);
            backdrop-filter: blur(10px);
            text-align: center;
            transition: transform 0.3s ease;
        }}

        .stat-card:hover {{
            transform: translateY(-5px);
            border-color: var(--primary);
        }}

        .stat-value {{
            font-size: 2.5rem;
            font-weight: 800;
            color: var(--accent);
            display: block;
        }}

        .stat-label {{
            color: var(--text-muted);
            text-transform: uppercase;
            letter-spacing: 1px;
            font-size: 0.8rem;
        }}

        .eval-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
            gap: 1.5rem;
            margin-bottom: 3rem;
        }}

        .eval-card {{
            background: rgba(30, 41, 59, 0.4);
            padding: 1.5rem;
            border-radius: 1rem;
            border: 1px solid rgba(255,255,255,0.05);
        }}

        .metric-row {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 1rem;
        }}

        .metric-name {{ color: var(--text-muted); font-size: 0.9rem; }}
        .metric-val {{ font-weight: 600; color: var(--primary); }}

        .progress-bar-bg {{
            width: 100%;
            height: 8px;
            background: rgba(255,255,255,0.05);
            border-radius: 4px;
            margin-top: 0.5rem;
        }}

        .progress-bar-fill {{
            height: 100%;
            background: linear-gradient(to right, var(--primary), var(--accent));
            border-radius: 4px;
            transition: width 1s ease-out;
        }}

        .search-container {{
            margin-bottom: 1.5rem;
            position: relative;
        }}

        #searchInput {{
            width: 100%;
            padding: 1rem 1.5rem;
            border-radius: 0.75rem;
            background: var(--card-bg);
            border: 1px solid rgba(255,255,255,0.1);
            color: white;
            font-size: 1rem;
            outline: none;
        }}

        #searchInput:focus {{
            border-color: var(--primary);
            box-shadow: 0 0 0 2px rgba(99, 102, 241, 0.2);
        }}

        .table-container {{
            background: var(--card-bg);
            border-radius: 1rem;
            border: 1px solid rgba(255,255,255,0.1);
            overflow: hidden;
            backdrop-filter: blur(10px);
        }}

        table {{
            width: 100%;
            border-collapse: collapse;
        }}

        th {{
            text-align: left;
            padding: 1.25rem;
            background: rgba(255,255,255,0.05);
            color: var(--text-muted);
            font-weight: 600;
            text-transform: uppercase;
            font-size: 0.8rem;
            letter-spacing: 1px;
        }}

        td {{
            padding: 1.25rem;
            border-bottom: 1px solid rgba(255,255,255,0.05);
        }}

        tr:hover td {{
            background: rgba(255,255,255,0.02);
        }}

        .score-pill {{
            padding: 0.5rem 1rem;
            border-radius: 2rem;
            font-weight: 600;
            font-size: 0.9rem;
        }}

        .score-high {{ background: rgba(34, 197, 94, 0.2); color: #4ade80; border: 1px solid rgba(74, 222, 128, 0.3); }}
        .score-mid {{ background: rgba(234, 179, 8, 0.2); color: #facc15; border: 1px solid rgba(250, 204, 21, 0.3); }}
        .score-low {{ background: rgba(239, 68, 68, 0.2); color: #f87171; border: 1px solid rgba(248, 113, 113, 0.3); }}

        .skills-tag {{
            display: inline-block;
            padding: 0.2rem 0.6rem;
            background: rgba(99, 102, 241, 0.1);
            border: 1px solid rgba(99, 102, 241, 0.2);
            border-radius: 0.4rem;
            margin-right: 0.4rem;
            font-size: 0.75rem;
            color: var(--primary);
        }}

        .verdict-tag {{
            font-weight: 600;
            font-size: 0.85rem;
        }}

        @keyframes fadeIn {{
            from {{ opacity: 0; transform: translateY(20px); }}
            to {{ opacity: 1; transform: translateY(0); }}
        }}

        tbody tr {{
            animation: fadeIn 0.5s ease forwards;
            opacity: 0;
        }}
    </style>
</head>
<body>
    <div class="container">
        <header>
            <h1>ATS Visual Intelligence</h1>
            <p style="color: var(--text-muted)">Semantic Resume Ranking & Explainable AI Insights</p>
        </header>

        <div class="section-title">Global Overview</div>
        <div class="stats-grid">
            <div class="stat-card">
                <span class="stat-value">{total_candidates}</span>
                <span class="stat-label">Total Resumes</span>
            </div>
            <div class="stat-card">
                <span class="stat-value">{avg_score}%</span>
                <span class="stat-label">Average Fit</span>
            </div>
            <div class="stat-card">
                <span class="stat-value">{top_score}%</span>
                <span class="stat-label">Top Recommendation</span>
            </div>
            <div class="stat-card">
                <span class="stat-value">SBERT</span>
                <span class="stat-label">Architecture</span>
            </div>
        </div>

        <div class="section-title">Model Evaluation (80/20 Test Split)</div>
        <div class="eval-grid" id="evalGrid">
            <!-- Metrics injected by JS -->
        </div>

        <div class="section-title">Candidate Rankings</div>
        <div class="search-container">
            <input type="text" id="searchInput" placeholder="Search candidates, roles or skills..." onkeyup="filterTable()">
        </div>

        <div class="table-container">
            <table id="rankingsTable">
                <thead>
                    <tr>
                        <th>ID</th>
                        <th>Role</th>
                        <th>Score</th>
                        <th>Verdict</th>
                        <th>Matched Skills</th>
                    </tr>
                </thead>
                <tbody id="tableBody">
                    <!-- Data injected here -->
                </tbody>
            </table>
        </div>
    </div>

    <script>
        const data = {data_json};
        const evalMetrics = {eval_json};
        const tableBody = document.getElementById('tableBody');
        const evalGrid = document.getElementById('evalGrid');

        function renderMetrics() {{
            const metrics = [
                {{ name: 'Accuracy', val: evalMetrics.accuracy }},
                {{ name: 'Precision', val: evalMetrics.precision }},
                {{ name: 'Recall', val: evalMetrics.recall }},
                {{ name: 'F1-Score', val: evalMetrics.f1_score }}
            ];

            evalGrid.innerHTML = metrics.map(m => `
                <div class="eval-card">
                    <div class="metric-row">
                        <span class="metric-name">${{m.name}}</span>
                        <span class="metric-val">${{(m.val * 100).toFixed(2)}}%</span>
                    </div>
                    <div class="progress-bar-bg">
                        <div class="progress-bar-fill" style="width: ${{m.val * 100}}%"></div>
                    </div>
                </div>
            `).join('');
        }}

        function renderTable(candidates) {{
            tableBody.innerHTML = '';
            candidates.forEach((c, index) => {{
                const row = document.createElement('tr');
                row.style.animationDelay = `${{index * 0.02}}s`;
                
                const scoreClass = c['Similarity Score'] > 75 ? 'score-high' : 
                                  c['Similarity Score'] > 50 ? 'score-mid' : 'score-low';
                
                const skills = c['Matched Skills'] ? c['Matched Skills'].split(',').map(s => `<span class="skills-tag">${{s.trim()}}</span>`).join('') : '<span style="color: #64748b">None</span>';

                row.innerHTML = `
                    <td>#${{c['Candidate ID']}}</td>
                    <td style="font-weight: 600; color: #e2e8f0">${{c['Role']}}</td>
                    <td><span class="score-pill ${{scoreClass}}">${{c['Similarity Score']}}%</span></td>
                    <td><span class="verdict-tag" style="color: ${{c['AI Verdict'] === 'High Match' ? '#4ade80' : c['AI Verdict'] === 'Partial Match' ? '#facc15' : '#f87171'}}">${{c['AI Verdict']}}</span></td>
                    <td>${{skills}}</td>
                `;
                tableBody.appendChild(row);
            }});
        }}

        function filterTable() {{
            const query = document.getElementById('searchInput').value.toLowerCase();
            const filtered = data.filter(c => 
                c['Role'].toLowerCase().includes(query) || 
                c['Matched Skills'].toLowerCase().includes(query) ||
                c['Candidate ID'].toString().includes(query)
            );
            renderTable(filtered);
        }}

        document.addEventListener('DOMContentLoaded', () => {{
            renderTable(data);
            renderMetrics();
        }});
    </script>
</body>
</html>
    """
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(html_content)
    
    print(f"Dashboard generated: {output_file}")

if __name__ == "__main__":
    generate_html()
