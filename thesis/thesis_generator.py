from ai.rag_engine import (
    research_chat
)

# =====================================
# THESIS / PROPOSAL GENERATOR
# =====================================

def generate_thesis(

    research_topic,

    proposal_type
):

    prompt = f"""

You are an academic research advisor.

Research Topic:

{research_topic}

Generate a complete:

{proposal_type}

Include:

1. Title

2. Abstract

3. Problem Statement

4. Research Objectives

5. Research Questions

6. Scope

7. Limitations

8. Methodology

9. Expected Outcomes

10. Future Work

11. References Guidance

Write professionally.

"""

    return research_chat(

        research_topic,

        prompt
    )