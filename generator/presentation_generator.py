from ai.rag_engine import (
    research_chat
)

# =====================================
# GENERATE PRESENTATION
# =====================================

def generate_presentation(

    paper_text,

    presentation_type="Research Presentation"
):

    prompt = f"""

You are an expert academic presentation designer.

RESEARCH PAPER:

{paper_text}

Generate a complete presentation.

Presentation Type:
{presentation_type}

Create:

Slide 1:
Title

Slide 2:
Abstract

Slide 3:
Introduction

Slide 4:
Problem Statement

Slide 5:
Literature Review

Slide 6:
Methodology

Slide 7:
Dataset

Slide 8:
Results

Slide 9:
Discussion

Slide 10:
Future Work

Slide 11:
Conclusion

Slide 12:
Thank You

Use concise bullet points.

"""

    return research_chat(

        paper_text,

        prompt
    )