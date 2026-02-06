import streamlit as st
from reader import extract_text
from clause_extractor import extract_clauses
from ner_engine import extract_entities
from risk_engine import detect_obligation, risk_score
from utils_lang import normalize_to_english
from llm_engine import analyze_clause
from pdf_report import create_pdf
from contract_classifier import classify_contract
from unfavorable_detector import detect_unfavorable
from suggestion_engine import suggest_fix
from audit_logger import log_audit

st.title("AI Legal Contract Risk Analyzer")

file = st.file_uploader("Upload Contract", type=["pdf","docx","txt"])

if file:
    raw = extract_text(file)
    text, lang = normalize_to_english(raw)
    st.write("Language:", lang)

    # Contract Type
    ctype = classify_contract(text)
    st.subheader(f"Contract Type: {ctype}")

    # NER
    entities = extract_entities(text)
    st.subheader("Detected Entities")
    st.json(entities)

    clauses = extract_clauses(text)
    results = []
    total = 0

    for c in clauses:
        clause_text = c["text"]

        ob = detect_obligation(clause_text)
        score, level = risk_score(clause_text)
        explanation = analyze_clause(clause_text)

        # NEW FEATURES
        bad = detect_unfavorable(clause_text)
        fix = suggest_fix(clause_text)

        total += score

        results.append({
            "Clause ID": c["clause_id"],
            "Obligation": ob,
            "Risk Level": level,
            "Unfavorable": bad,
            "Suggestion": fix,
            "Explanation": explanation
        })

    avg = total / len(clauses)
    overall = "High" if avg >= 8 else "Medium" if avg >= 4 else "Low"
    st.subheader(f"Overall Risk: {overall} ({avg:.2f})")

    for r in results:
        st.markdown(f"### Clause {r['Clause ID']}")
        st.write("Type:", r["Obligation"])
        st.write("Risk:", r["Risk Level"])
        st.write("Unfavorable:", r["Unfavorable"])
        st.write("Suggestion:", r["Suggestion"])
        st.write(r["Explanation"])

    # Audit log
    log_audit({
        "contract_type": ctype,
        "overall_risk": overall,
        "results": results
    })

    # PDF
    create_pdf(results, overall)
    with open("contract_report.pdf","rb") as f:
        st.download_button("Download PDF Report", f, "contract_report.pdf")
