import streamlit as st
from calc import compute_values, STAMP_DEFAULT

st.set_page_config(page_title="حاسبة الاستهلاك (سواقط2)", layout="centered")

# --- Styling (mobile friendly) ---
st.markdown(
    '''
    <style>
    .block-container { padding-top: 2rem; padding-bottom: 2rem; max-width: 850px; }
    .stMetric { text-align: center; }
    .biglabel { font-weight: 600; font-size: 1.05rem; margin-top: 0.25rem; }
    .subtle { color: #6b7280; font-size: 0.9rem; }
    .section { padding: 1rem; border: 1px solid #e5e7eb; border-radius: 14px; background: #fafafa; }
    </style>
    ''',
    unsafe_allow_html=True
)

st.title("حاسبة الاستهلاك (سواقط2) – نسخة ويب")
st.caption("أدخل القراءات والتسعير—نعرض لك **الكمية المستهدفة F8** و**القيمة المستهدفة F9** فقط.")

with st.form("inputs"):
    st.markdown("### المدخلات")
    colA, colB = st.columns(2)
    with colA:
        st.markdown("#### قراءة البداية")
        b2 = st.number_input("B2: الإستهلاك الكلي – بداية", value=0.0, step=0.001, format="%.3f")
        c2 = st.number_input("C2: استهلاك الشهر السابق – بداية", value=0.0, step=0.1, format="%.1f")
        d2 = st.number_input("D2: الاستهلاك الحالي – بداية (م³)", value=0.0, step=0.1, format="%.1f")
        e2 = st.number_input("E2: الرصيد المتوفر – بداية", value=0.0, step=0.001, format="%.3f")
        topup1 = st.number_input("C7: صافي قيمة الشحن 1", value=0.0, step=0.01, format="%.2f")
        topup2 = st.number_input("C8: صافي قيمة الشحن 2", value=0.0, step=0.01, format="%.2f")
    with colB:
        st.markdown("#### قراءة النهاية")
        b3 = st.number_input("B3: الإستهلاك الكلي – نهاية", value=0.0, step=0.001, format="%.3f")
        c3 = st.number_input("C3: استهلاك الشهر السابق – نهاية", value=0.0, step=0.1, format="%.1f")
        d3 = st.number_input("D3: الاستهلاك الحالي – نهاية (م³)", value=0.0, step=0.1, format="%.1f")
        e3 = st.number_input("E3: الرصيد المتوفر – نهاية", value=0.0, step=0.001, format="%.3f")

        st.markdown("#### التسعير")
        p1 = st.number_input("Price Tier 1 (B9)", value=2.50, step=0.01, format="%.2f")
        stamp = st.number_input("دمغة الاستهلاك (B12)", value=float(STAMP_DEFAULT), step=0.001, format="%.3f")

    submitted = st.form_submit_button("احسب F8 / F9", use_container_width=True)

if submitted:
    res = compute_values(
        b2=b2, c2=c2, d2=d2, e2=e2,
        b3=b3, c3=c3, d3=d3, e3=e3,
        topup1=topup1, topup2=topup2,
        p1=p1, stamp=stamp
    )
    st.markdown("### النتائج")
    m1, m2 = st.columns(2)
    with m1:
        st.metric(label="F8 — الكمية المستهدفة (m³)", value=f"{res['F8']:.1f}")
    with m2:
        st.metric(label="F9 — القيمة المستهدفة (EGP)", value=f"{res['F9']:.3f}")

    with st.expander("تفاصيل الحساب (اختياري)"):
        st.write({
            "F6": res["F6"],
            "F10": res["F10"],
            "F11": res["F11"]
        })

st.markdown('---')
st.markdown(
    '''
    **ملاحظات:**  
    - F8 = B3 − D3 − B2 + D2  
    - F9 = (F6 + F10) − (E3 + F11) حيث F6 = E2 + (C7 + C8)، وF10/‏F11 تُحسبان بسعر الشرائح + الدمغة **بدون رسوم**.
    - الواجهة متوافقة مع الموبايل؛ أضِف الصفحة للشاشة الرئيسية في هاتفك لسهولة الوصول.
    '''
)
