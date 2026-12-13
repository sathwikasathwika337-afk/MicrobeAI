KNOWLEDGE = {
    "bacteria": "Bacteria are single-celled prokaryotes. Examples include E. coli, Lactobacillus, and Bacillus.",
    "fungi": "Fungi are eukaryotes such as yeasts and molds. Many have cell walls containing chitin.",
    "protozoa": "Protozoa are a diverse group of mostly unicellular eukaryotes, such as Amoeba and Paramecium."
}

def get_answer(question):
    q = question.lower()
    if any(x in q for x in ["hello", "hi", "hey"]):
        return "Hello! I am MicrobeBot. Ask me about bacteria, fungi, protozoa, or microscopy."
    for name, answer in KNOWLEDGE.items():
        if name in q:
            return answer
    if "difference" in q or "compare" in q:
        return "Bacteria are prokaryotic. Fungi and protozoa are eukaryotic. Fungi can be unicellular or multicellular, while protozoa are mostly unicellular."
    return "I can help with basic educational information about bacteria, fungi, protozoa, and microscopy. Try asking about one of these topics."
