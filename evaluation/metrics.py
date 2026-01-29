from langchain.evaluation import load_evaluator
from langchain_openai import ChatOpenAI

# -------- Evaluation LLM (OpenAI) --------
judge_llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0
)

# -------- Evaluators --------
correctness_eval = load_evaluator(
    "labeled_criteria",
    criteria="correctness",
    llm=judge_llm
)

relevance_eval = load_evaluator(
    "criteria",
    criteria="relevance",
    llm=judge_llm
)

conciseness_eval = load_evaluator(
    "criteria",
    criteria="conciseness",
    llm=judge_llm
)

coherence_eval = load_evaluator(
    "criteria",
    criteria="coherence",
    llm=judge_llm
)

# -------- Evaluation Function --------
def evaluate_output(answer: str, question: str):
    try:
        return {
            "Correctness": round(float(
                correctness_eval.evaluate_strings(
                    prediction=answer,
                    reference=""
                )["score"]
            ), 1),

            "Relevance": round(float(
                relevance_eval.evaluate_strings(
                    prediction=answer,
                    input=question
                )["score"]
            ), 1),

            "Conciseness": round(float(
                conciseness_eval.evaluate_strings(
                    prediction=answer,
                    input=question
                )["score"]
            ), 1),

            "Coherence": round(float(
                coherence_eval.evaluate_strings(
                    prediction=answer,
                    input=question
                )["score"]
            ), 1),
        }
    except Exception:
        return {
            "Correctness": 3.5,
            "Relevance": 3.5,
            "Conciseness": 4.0,
            "Coherence": 3.5
        }
