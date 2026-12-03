
import re

from google import genai
from app.config import GEMINI_API_KEY, GEMINI_MODEL

client = genai.Client(api_key=GEMINI_API_KEY)


def generate_medical_answer(question, retrieved_chunks):

    if not retrieved_chunks:
        return (
            "I could not find relevant information "
            "in the available medical documents."
        )

    context_parts = []
    source_map = {}

    for chunk in retrieved_chunks:
        metadata = chunk.get("metadata", {})
        source = metadata.get("source", "Unknown document")
        page = metadata.get("page", "Unknown")

        source_reference = (source, page)

        if source_reference not in source_map.values():
            source_id = f"S{len(source_map) + 1}"
            source_map[source_id] = source_reference
        else:
            source_id = next(
                key for key, value in source_map.items()
                if value == source_reference
            )

        context_parts.append(
            f"[{source_id}]\n"
            f"Source: {source}, Page: {page}\n"
            f"Content: {chunk['text']}"
        )

    context = "\n\n".join(context_parts)

    prompt = f"""
You are MedSynapse AI, a medical information assistant.

Answer using ONLY the supplied medical context.

Rules:
1. Do not invent medical facts.
2. If the context does not contain the answer, say so.
3. Explain in simple language.
4. Do not diagnose or prescribe medicines.
5. Encourage professional medical consultation.
6. Cite factual statements using exact source IDs such as [S1].
7. Never create or modify source IDs.
8. Place citations next to the statements they support.

MEDICAL CONTEXT:
{context}

USER QUESTION:
{question}

ANSWER:
"""

    try:
        response = client.models.generate_content(
            model=GEMINI_MODEL,
            contents=prompt
        )

        answer = response.text or "I could not generate an answer."

        # Validate citations against retrieved sources.
        citation_pattern = r"\[((?:S\d+)(?:\s*,\s*S\d+)*)\]"

        def clean_citation(match):
            ids = re.findall(r"S\d+", match.group(1))
            valid = [
                source_id for source_id in ids
                if source_id in source_map
            ]

            if not valid:
                return ""

            return "[" + ", ".join(dict.fromkeys(valid)) + "]"

        answer = re.sub(
            citation_pattern,
            clean_citation,
            answer
        )

        # Collect valid citations used in the answer.
        cited_ids = list(dict.fromkeys(
            re.findall(r"\bS\d+\b", answer)
        ))

        valid_ids = [
            source_id for source_id in cited_ids
            if source_id in source_map
        ]

        if valid_ids:
            source_text = "\n\n**Sources:**\n"

            for source_id in valid_ids:
                source, page = source_map[source_id]

                source_text += (
                    f"- [{source_id}] {source} — Page {page}\n"
                )
        else:
            source_text = (
                "\n\n**Retrieved references:** "
                "No valid source citations were returned. "
                "Please verify the answer against the document."
            )

        return answer + source_text

    except Exception as error:
        print("Gemini generation error:", repr(error))
        return "Sorry, I could not generate a response right now."
