import streamlit as st

st.set_page_config(page_title="DNA Analyzer", page_icon="🧬")

st.title("🧬 DNA Analyzer")
st.write("Analyze a DNA sequence and calculate its GC content.")

dna_sequence = st.text_area(
    "Enter a DNA Sequence:",
    height=150
)

if st.button("Analyze"):

    dna_sequence = dna_sequence.upper().replace(" ", "").replace("\n", "")

    valid_bases = {"A", "T", "G", "C"}

    if not dna_sequence:
        st.warning("Please enter a DNA sequence.")

    elif not set(dna_sequence).issubset(valid_bases):
        st.error("Invalid DNA sequence! Use only A, T, G, and C.")

    else:
        length = len(dna_sequence)

        a_count = dna_sequence.count("A")
        t_count = dna_sequence.count("T")
        g_count = dna_sequence.count("G")
        c_count = dna_sequence.count("C")

        gc_content = ((g_count + c_count) / length) * 100

        st.success("Analysis Complete!")

        st.subheader("Sequence Statistics")

        st.write(f"**Sequence Length:** {length}")
        st.write(f"**Adenine (A):** {a_count}")
        st.write(f"**Thymine (T):** {t_count}")
        st.write(f"**Guanine (G):** {g_count}")
        st.write(f"**Cytosine (C):** {c_count}")

        st.subheader("GC Content")
        st.write(f"**GC Content:** {gc_content:.2f}%")

        if gc_content > 60:
            st.info("High GC Content")
        elif gc_content < 40:
            st.info("Low GC Content")
        else:
            st.info("Moderate GC Content")
    