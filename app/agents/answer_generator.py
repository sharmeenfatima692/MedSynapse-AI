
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

        # Assign one ID to each unique document page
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

7. Cite factual statements using the exact source IDs
   provided in the context, such as [S1] or [S2].
8. Never create or modify source IDs.
9. If a statement is not supported by the context,
   do not present it as an established fact.
10. Use citations next to the statements they support.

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

        answer = response.text or (
            "I could not generate an answer."
        )

        # Keep only citation IDs that actually exist
        cited_ids = list(dict.fromkeys(
            re.findall(r"S\d+", answer)
        ))

        valid_ids = [
            source_id for source_id in cited_ids
            if source_id in source_map
        ]

        # Remove invalid source IDs, if any
        answer = re.sub(
            r"\[(S\d+)\]",
            lambda match: (
                match.group(0)
                if match.group(1) in source_map
                else ""
            ),
            answer
        )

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
        print("Gemini generation error:", error)
        return "Sorry, I could not generate a response right now."
