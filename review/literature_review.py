from ai.rag_engine import (
    research_chat
)

# =====================================
# GENERATE LITERATURE REVIEW
# =====================================

def generate_literature_review(

    papers_text
):

    prompt = f"""

You are an expert academic researcher.

Generate a professional literature review.

RESEARCH PAPERS:

{papers_text}

Provide:

1. Introduction

2. Related Work

3. Methodology Comparison

4. Research Findings

5. Research Gaps

6. Future Research Directions

7. Conclusion

Write in academic style.

"""

    return research_chat(

        papers_text,

        prompt
    )