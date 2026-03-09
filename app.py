import streamlit as st

# --- หัวข้อ Web App ---
st.title("🩺 NF Risk Assessment Tool")
st.subheader("Hybrid Clinical & Lab Scoring System")
st.write("เครื่องมือช่วยประเมินความเสี่ยง Necrotizing Fasciitis สำหรับศัลยแพทย์")

# --- ส่วนที่ 1: Clinical Signs (ใช้ Checkbox) ---
st.header("1. Clinical Findings")
col1, col2 = st.columns(2)

with col1:
    pain = st.checkbox("Pain out of proportion (ปวดรุนแรงผิดปกติ)")
    edema = st.checkbox("Hard edema / Woody induration (บวมตึงแข็ง)")
    necrosis = st.checkbox("Skin bullae / Necrosis (มีตุ่มน้ำหรือผิวตาย)")

# --- ส่วนที่ 2: Lab Results (ใช้ Slider หรือ Input) ---
st.header("2. Laboratory Results")
wbc = st.number_input("WBC Count (cells/uL)", value=10000, step=500)
sodium = st.number_input("Sodium (mmol/L)", value=140, step=1)

# --- ตรรกะการคำนวณ ---
score = 0
if pain: score += 3
if edema: score += 2
if necrosis: score += 1
if wbc > 15000: score += 2
if sodium < 135: score += 2

# --- การแสดงผลลัพธ์ ---
st.divider()
st.header(f"Total Score: {score} / 10")

if score >= 7:
    st.error("🚨 HIGH RISK: พิจารณา Surgical Exploration ทันที!")
elif score >= 4:
    st.warning("⚠️ INTERMEDIATE RISK: แนะนำทำ Imaging และติดตามอาการอย่างใกล้ชิด")
else:
    st.success("✅ LOW RISK: แนะนำรักษาตามอาการและประเมินซ้ำ")

st.info("Note: เครื่องมือนี้ใช้เพื่อประกอบการตัดสินใจเท่านั้น ไม่สามารถทดแทนดุลยพินิจของแพทย์ได้")