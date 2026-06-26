import streamlit as st

st.set_page_config(
    page_title="Lower Limb Bones & Soft Tissue",
    page_icon="🩺",
    layout="centered"
)

st.title("Lower Limb Bones, Ligaments & Tendons")
st.caption("Fracture • Arthritis • Ligament • Tendon • Tumor")
st.caption("Doctor Quick Reminder • Rule-based • No AI")

st.warning(
    "Concise clinical reminder only. Use clinical judgment and local referral guidelines."
)

tab1, tab2 = st.tabs(["🚩 Red Flags", "🧠 Differential Diagnoses"])

with tab1:
    st.subheader("Red Flags")

    st.markdown("""
### Trauma
- Suspected fracture or dislocation
- Unable to bear weight
- Open fracture or deep wound
- Severe deformity
- High-energy injury

### Neurovascular
- Pale, cold, pulseless foot
- Progressive numbness or weakness
- Severe pain out of proportion
- Suspected compartment syndrome

### Infection / Joint
- Hot swollen joint with fever
- Suspected septic arthritis
- Rapidly spreading cellulitis
- Diabetic foot infection

### Tumor / Systemic
- Persistent night pain
- Unexplained weight loss
- Enlarging bone or soft tissue mass
- Pathological fracture

### Spine / Neurologic
- New foot drop
- Saddle anesthesia
- Bladder or bowel dysfunction
""")

with tab2:
    st.subheader("Differential Diagnoses")

    st.markdown("""
### Bone / Fracture
- Hip fracture
- Femoral fracture
- Tibia / fibula fracture
- Patella fracture
- Ankle fracture
- Metatarsal fracture
- Stress fracture

### Joint / Arthritis
- Hip osteoarthritis
- Knee osteoarthritis
- Ankle osteoarthritis
- Rheumatoid arthritis
- Gout
- Pseudogout
- Septic arthritis

### Ligament / Meniscus
- ACL / PCL injury
- MCL / LCL injury
- Meniscus tear
- Ankle sprain
- Syndesmotic injury

### Tendon
- Patellar tendinopathy
- Quadriceps tendon injury
- Achilles tendinopathy
- Achilles rupture
- Peroneal tendinopathy
- Posterior tibial tendon dysfunction

### Tumor / Others
- Bone cyst
- Osteoid osteoma
- Primary bone tumor
- Bone metastasis
- Soft tissue sarcoma
- Myofascial pain syndrome
""")

st.divider()

st.caption("KU KPS Infirmary")
