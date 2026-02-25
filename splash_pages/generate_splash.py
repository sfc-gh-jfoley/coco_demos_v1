#!/usr/bin/env python3
"""
Splash Page Generator
Creates landing pages from TMT demo configurations
"""

TEMPLATE = '''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title} | Snowflake TMT Demo</title>
    <style>
        :root {{ --sf-blue: #29B5E8; --sf-dark: #1E2A3A; --sf-light: #F5F7FA; --sf-accent: #FF6B35; --brand: {brand_color}; }}
        * {{ margin: 0; padding: 0; box-sizing: border-box; }}
        body {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; color: var(--sf-dark); line-height: 1.6; }}
        .header {{ background: linear-gradient(135deg, var(--brand) 0%, color-mix(in srgb, var(--brand) 70%, white) 100%); color: white; padding: 60px 20px; text-align: center; }}
        .header h1 {{ font-size: 2.5rem; margin-bottom: 10px; text-transform: uppercase; letter-spacing: 2px; }}
        .header .subtitle {{ font-size: 1.2rem; opacity: 0.9; margin-bottom: 20px; }}
        .header .meta {{ font-size: 0.95rem; opacity: 0.7; }}
        .container {{ max-width: 900px; margin: 0 auto; padding: 40px 20px; }}
        .intro {{ font-size: 1.1rem; margin-bottom: 40px; color: #555; }}
        .highlight {{ background: var(--sf-light); border-left: 4px solid var(--brand); padding: 20px; margin: 30px 0; border-radius: 0 8px 8px 0; }}
        .highlight a {{ color: var(--sf-blue); text-decoration: none; font-weight: 600; }}
        .section-title {{ font-size: 1.4rem; color: var(--sf-dark); margin: 40px 0 20px; padding-bottom: 10px; border-bottom: 2px solid var(--brand); }}
        .agenda {{ list-style: none; }}
        .agenda li {{ padding: 15px 0; border-bottom: 1px solid #eee; display: flex; align-items: flex-start; }}
        .agenda li:last-child {{ border-bottom: none; }}
        .agenda .bullet {{ width: 30px; height: 30px; background: var(--brand); color: white; border-radius: 50%; display: flex; align-items: center; justify-content: center; font-weight: bold; margin-right: 15px; flex-shrink: 0; }}
        .agenda .content {{ flex: 1; }}
        .agenda .content strong {{ display: block; margin-bottom: 4px; }}
        .agenda .content span {{ font-size: 0.9rem; color: #666; }}
        .cta-section {{ background: var(--brand); color: white; padding: 50px 20px; text-align: center; margin-top: 50px; }}
        .cta-button {{ display: inline-block; background: white; color: var(--brand); padding: 15px 40px; border-radius: 30px; text-decoration: none; font-weight: 600; font-size: 1.1rem; }}
        .objects-table {{ width: 100%; border-collapse: collapse; margin: 20px 0; }}
        .objects-table th, .objects-table td {{ padding: 12px; text-align: left; border-bottom: 1px solid #eee; }}
        .objects-table th {{ background: var(--sf-light); font-weight: 600; }}
        .objects-table code {{ background: #e8e8e8; padding: 2px 8px; border-radius: 4px; font-size: 0.85rem; }}
        .footer {{ text-align: center; padding: 30px; color: #888; font-size: 0.85rem; }}
        .tag {{ display: inline-block; background: var(--brand); color: white; padding: 4px 12px; border-radius: 20px; font-size: 0.8rem; margin-right: 8px; margin-bottom: 8px; }}
    </style>
</head>
<body>
    <header class="header">
        <h1>{title}</h1>
        <div class="subtitle">{subtitle}</div>
        <div class="meta">{vertical} | Cortex Code CLI Workshop</div>
    </header>
    <div class="container">
        <p class="intro">{intro}</p>
        <div class="highlight">
            <strong>Powered by Snowflake Cortex</strong><br>
            This demo uses <a href="https://www.snowflake.com/en/data-cloud/cortex/">Snowflake Cortex</a> 
            to deliver AI-powered analytics with semantic views, search services, and intelligent agents.
        </div>
        <h3 class="section-title">What You'll Experience</h3>
        <ul class="agenda">{agenda}</ul>
        <h3 class="section-title">Demo Objects</h3>
        <table class="objects-table">
            <tr><th>Object</th><th>Name</th></tr>
            {objects}
        </table>
        <h3 class="section-title">Sample Questions</h3>
        <ul class="agenda">{questions}</ul>
        <h3 class="section-title">Key Capabilities</h3>
        <div style="margin: 20px 0;">{tags}</div>
    </div>
    <div class="cta-section">
        <h2>Ready to Explore?</h2>
        <p style="margin-bottom: 25px; opacity: 0.9;">Open the agent in Snowsight and start asking questions</p>
        <a href="#" class="cta-button">Launch Agent →</a>
    </div>
    <footer class="footer">© 2026 Snowflake Inc. | TMT Demo Framework | Built with Cortex Code CLI</footer>
</body>
</html>'''

DEMOS = {
    "telco_call_transcripts": {
        "title": "Network Operations AI",
        "subtitle": "Call Transcript Analysis for Network Optimization",
        "vertical": "Telecommunications",
        "brand_color": "#1a472a",
        "intro": "Every customer call contains valuable intelligence about network performance. This demo shows how AI can analyze call center transcripts to identify coverage gaps, recurring issues, and optimization opportunities.",
        "agenda": [
            ("Call Transcript Intelligence", "Analyze support calls across regions, network types, and issue categories"),
            ("Network Health Scoring", "AI-generated scores based on signal quality, drops, escalations, and sentiment"),
            ("Regional Performance Analysis", "Identify which regions have the most complaints"),
            ("Semantic Transcript Search", "Search call notes for specific issues or troubleshooting patterns"),
        ],
        "objects": [
            ("Database", "TMT_TELCO_DEMO"),
            ("Table", "TMT_TELCO_DEMO.NETWORK_OPS.CALL_TRANSCRIPTS"),
            ("Semantic View", "CALL_ANALYSIS_SEMANTIC_VIEW"),
            ("Search Service", "TRANSCRIPT_SEARCH"),
            ("Agent", "NETWORK_ANALYST"),
        ],
        "questions": [
            "What regions have the most network complaints?",
            "Show all dropped calls on 5G network",
            "Which issue categories have longest call durations?",
        ],
        "tags": ["Call Analytics", "Network Optimization", "Sentiment Analysis", "Cortex Search"],
    },
    "media_viewer_engagement": {
        "title": "Content Personalization AI",
        "subtitle": "Viewer Sentiment Analysis & Recommendation Optimization",
        "vertical": "Media & Entertainment",
        "brand_color": "#1E2A3A",
        "intro": "Understanding viewer sentiment and optimizing recommendations is critical for reducing churn and maximizing engagement. Transform raw viewing data into actionable content strategy insights.",
        "agenda": [
            ("Viewer Engagement Analytics", "Analyze viewing sessions across platforms, genres, and viewer segments"),
            ("Sentiment Analysis", "Real-time sentiment scoring from viewer reviews and engagement signals"),
            ("Recommendation Performance", "Track which recommendation sources drive the best completion rates"),
            ("Churn Risk Identification", "Identify churning viewers who previously showed high engagement"),
        ],
        "objects": [
            ("Database", "TMT_MEDIA_DEMO"),
            ("Table", "TMT_MEDIA_DEMO.CONTENT.VIEWER_ENGAGEMENT"),
            ("Semantic View", "CONTENT_SEMANTIC_VIEW"),
            ("Search Service", "CONTENT_SEARCH"),
            ("Agent", "CONTENT_ANALYST"),
        ],
        "questions": [
            "What genres have highest completion rates?",
            "Which platforms have best engagement?",
            "What content drives binge watching?",
        ],
        "tags": ["Real-time Personalization", "Sentiment Analysis", "Churn Prediction", "Cortex Analyst"],
    },
}

def generate_agenda(items):
    html = ""
    for i, (title, desc) in enumerate(items, 1):
        html += f'<li><div class="bullet">{i}</div><div class="content"><strong>{title}</strong><span>{desc}</span></div></li>'
    return html

def generate_objects(items):
    return "".join(f'<tr><td>{k}</td><td><code>{v}</code></td></tr>' for k, v in items)

def generate_questions(items):
    return "".join(f'<li><div class="bullet">?</div><div class="content"><strong>{q}</strong></div></li>' for q in items)

def generate_tags(items):
    return "".join(f'<span class="tag">{t}</span>' for t in items)

if __name__ == "__main__":
    import os
    out_dir = os.path.dirname(__file__)
    
    for name, config in DEMOS.items():
        html = TEMPLATE.format(
            title=config["title"],
            subtitle=config["subtitle"],
            vertical=config["vertical"],
            brand_color=config["brand_color"],
            intro=config["intro"],
            agenda=generate_agenda(config["agenda"]),
            objects=generate_objects(config["objects"]),
            questions=generate_questions(config["questions"]),
            tags=generate_tags(config["tags"]),
        )
        
        out_path = os.path.join(out_dir, f"{name}.html")
        with open(out_path, "w") as f:
            f.write(html)
        print(f"Generated: {out_path}")
