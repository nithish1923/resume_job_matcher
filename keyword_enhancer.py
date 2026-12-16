import os
from openai import OpenAI


def suggest_keywords(resume_text, top_jobs):
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise RuntimeError("Configure OPENAI_API_KEY in Streamlit secrets or the environment to generate keyword suggestions.")

    client = OpenAI(api_key=api_key)
    job_descriptions = "\n".join(job.get("description", "") for job in top_jobs)
    prompt = f"""Given the resume below:
{resume_text}

And the following job descriptions:
{job_descriptions}

Suggest relevant, truthful keywords the candidate could use when they accurately reflect their experience.
Do not invent skills or claim experience that is not present in the resume.
"""
    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": prompt}],
    )
    return response.choices[0].message.content
