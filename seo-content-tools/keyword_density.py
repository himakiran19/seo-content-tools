"""
SEO Keyword Density Analyzer
"""
import re
from collections import Counter

def analyze(text, target_keyword=None):
    text_lower = text.lower()
    words = re.findall(r'\b[a-z]{3,}\b', text_lower)
    total = len(words)
    freq = Counter(words)

    print(f"\n📊 SEO Content Analysis")
    print(f"Total words: {total}")
    print(f"\nTop 10 keywords:")
    for word, count in freq.most_common(10):
        density = (count / total) * 100
        print(f"  {word:<20} {count:>4}x  ({density:.1f}%)")

    if target_keyword:
        kw = target_keyword.lower()
        count = text_lower.count(kw)
        density = (count / total) * 100
        status = "✅ Good" if 1 <= density <= 2 else "⚠ Adjust"
        print(f"\nTarget keyword: '{target_keyword}'")
        print(f"  Count: {count}  Density: {density:.1f}%  {status}")

def check_meta(title, description):
    print(f"\n🔍 Meta Tag Check")
    t_len = len(title)
    d_len = len(description)
    print(f"Title ({t_len} chars): {'✅' if 50 <= t_len <= 60 else '⚠ Adjust (ideal: 50-60)'}")
    print(f"Description ({d_len} chars): {'✅' if 150 <= d_len <= 160 else '⚠ Adjust (ideal: 150-160)'}")

if __name__ == "__main__":
    sample = """
    Full stack developer building web applications with React and Node.js.
    Experience in AI automation, n8n workflows, and PostgreSQL databases.
    Open to full stack developer roles across India.
    """
    analyze(sample, target_keyword="full stack developer")
    check_meta(
        "Hima Kiran | Full Stack Developer India",
        "Full Stack Developer with React, Node.js, and AI automation experience. Open to remote roles."
    )
