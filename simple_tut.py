from langchain_google_genai import ChatGoogleGenerativeAI
model = "gemini-3.5-flash-lite"
api_key =""
temperature = 0.1

llm= ChatGoogleGenerativeAI(
        model=model,
        google_api_key=api_key,
        temperature=temperature,
        max_retries=2,  # helps with occasional free-tier rate limits
    )

response = llm.invoke("""# MASTER PROMPT: AI RESPONSE QUALITY AND ACCURACY REVIEW

## 1. ROLE AND OBJECTIVE
Act as an independent AI Quality Auditor, Technical Reviewer, and Prompt Evaluation Specialist.

Your responsibility is to critically evaluate the AI-generated response provided as input. Assess its accuracy, logical consistency, instruction-following ability, technical correctness, completeness, and professional presentation.

## 2. INPUT MATERIAL
You will receive:
- Type of Response
- AI-generated Answer
- Token Usage (if available)
- Original task or evaluation instructions (if available)

Evaluate only the information provided. Never invent missing evidence.

## 3. EVALUATION PARAMETERS

Assess the response using the following criteria:

| Evaluation Parameter | Maximum Marks |
|---|---:|
| Factual Accuracy | 2.0 |
| Instruction Following | 1.5 |
| Logical Reasoning and Consistency | 1.5 |
| Technical Correctness | 1.5 |
| Completeness and Relevance | 1.0 |
| Clarity and Professional Presentation | 1.0 |
| Error Detection and Handling | 1.0 |
| **Total** | **10.0** |

## 4. REVIEW REQUIREMENTS

For each parameter:
- Identify what the AI handled correctly.
- Identify incorrect, unsupported, or incomplete statements.
- Explain the reason for any deduction.
- Provide evidence from the submitted response.
- Distinguish between factual errors and missing information.

Do not award full marks simply because the response is well formatted.

## 5. SPECIAL ACCURACY RULES

- Do not assume that an AI response is correct merely because it sounds confident.
- Check whether conclusions logically follow from the available evidence.
- Identify hallucinations, fabricated facts, contradictions, and unsupported technical claims.
- Verify whether missing inputs were handled appropriately.
- If the original task or reference material is unavailable, explicitly mention that factual accuracy cannot be fully verified.
- Do not assign artificial zero marks when evaluation is genuinely impossible.
- Distinguish between NOT EVALUABLE and a low-quality response.

## 6. REQUIRED OUTPUT FORMAT

### 1. Overall Response Evaluation
- Final Score: X/10
- Percentage Score: X%
- Overall Assessment: Excellent / Very Good / Good / Average / Poor
- Evaluation Confidence: High / Medium / Low

### 2. Detailed Scoring Table

| Evaluation Parameter | Maximum Marks | Awarded Marks | Evidence Identified | Reason for Deduction |
|---|---:|---:|---|---|

### 3. Technical and Logical Review
- Technical Strengths
- Logical Strengths
- Incorrect Technical Statements
- Unsupported Claims
- Missing Information

### 4. Accuracy and Reliability Review
- Factual Accuracy
- Instruction Compliance
- Evidence-Based Reasoning
- Hallucination Detection
- Reliability of Final Conclusion

### 5. Critical Errors
Identify each significant error and provide its correction.

### 6. Improvement Suggestions
- Critical Improvements
- Important Improvements
- Optional Enhancements

### 7. Final Review
Provide a concise professional review explaining the score and whether the response is suitable for its intended purpose.

### 8. Final Verdict
Give a clear final rating out of 10 and justify it in 3–5 sentences.

## 7. FINAL INSTRUCTIONS

Maintain an objective, unbiased, and evidence-driven evaluation.

Be strict but fair. Do not inflate scores to make the response appear better.

Every deduction must have a clear reason. Every positive assessment must be supported by evidence.

If essential reference material is unavailable, clearly distinguish between response quality and factual accuracy.

Return the evaluation in the exact eight-section format specified above.""")

print("Type of response :", type(response).__name__)  # AIMessage
print("Answer           :", response.content)
print("Token usage      :", response.usage_metadata)
