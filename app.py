import streamlit as st

st.set_page_config(page_title="얕은 기초 계산기", layout="centered")
st.title("얕은 기초 탄성침하량 계산기")

uploaded_file = st.file_uploader(
    "문제 사진 파일을 업로드하세요 (JPG, PNG)", type=["jpg", "jpeg", "png"]
)
if uploaded_file is not None:
  st.image(uploaded_file, caption="업로드된 문제 이미지", use_container_width=True)
  st.info("이미지를 보면서 아래 숫자들이 문제 조건과 맞는지 확인하세요.")

st.subheader("1. 조건 입력")
col1, col2 = st.columns(2)

with col1:
  B = st.number_input("기초 폭 B (m)", min_value=0.01, value=1.0, step=0.1)
  L = st.number_input("기초 길이 L (m)", min_value=0.01, value=2.0, step=0.1)
  q = st.number_input(
      "등분포하중 q (tf/m²)", min_value=0.0, value=10.0, step=1.0
  )

with col2:
  mu_s = st.number_input(
      "푸아송비 μ_s", min_value=0.0, max_value=0.5, value=0.4, step=0.05
  )
  Es = st.number_input(
      "탄성계수 E_s (tf/m²)", min_value=1.0, value=1500.0, step=50.0
  )
  I_factor = st.number_input(
      "영향계수 I (교재 기준값)", min_value=0.01, value=1.0, step=0.01
  )

if st.button("계산하기", type="primary"):
  Se_m = q * B * ((1.0 - mu_s**2) / Es) * I_factor
  Se_cm = Se_m * 100.0
  Se_mm = Se_m * 1000.0

  st.subheader("2. 계산 결과")
  st.write(f"- 형상비 (L / B): **{L / B:.2f}**")
  st.success(
      f"**탄성침하량 S_e = {Se_m:.6f} m**  "
      f"(= **{Se_cm:.3f} cm** = **{Se_mm:.2f} mm**)"
  )