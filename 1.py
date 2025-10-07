import streamlit as st

# =========================
# إعداد الصفحة
# =========================
st.set_page_config(
    page_title="تحويل المبلغ إلى كتابة بالعربية الفصحى",
    page_icon="💰",
    layout="centered"
)
st.markdown("<h2 style='text-align:center;'>تحويل المبلغ إلى كتابة بالعربية الفصحى</h2>", unsafe_allow_html=True)
st.write("")

# =========================
# بيانات الأرقام
# =========================
ones = ["", "واحد", "اثنان", "ثلاثة", "أربعة", "خمسة", "ستة", "سبعة", "ثمانية", "تسعة"]
tens = ["", "عشرة", "عشرون", "ثلاثون", "أربعون", "خمسون", "ستون", "سبعون", "ثمانون", "تسعون"]
teens = ["أحد عشر", "اثنا عشر", "ثلاثة عشر", "أربعة عشر", "خمسة عشر",
         "ستة عشر", "سبعة عشر", "ثمانية عشر", "تسعة عشر"]

hundreds = ["", "مائة", "مائتان", "ثلاثمائة", "أربعمائة",
            "خمسمائة", "ستمائة", "سبعمائة", "ثمانمائة", "تسعمائة"]

scales = ["", "ألف", "مليون", "مليار", "تريليون"]

# =========================
# دوال التحويل
# =========================
def convert_hundreds(n):
    n = int(n)
    if n == 0:
        return ""
    elif n < 10:
        return ones[n]
    elif n == 10:
        return "عشرة"
    elif 11 <= n <= 19:
        return teens[n - 11]
    elif 20 <= n <= 99:
        one = n % 10
        ten = n // 10
        if one == 0:
            return tens[ten]
        else:
            return f"{ones[one]} و{tens[ten]}"
    else:
        hundred = n // 100
        rest = n % 100
        if rest == 0:
            return hundreds[hundred]
        else:
            return f"{hundreds[hundred]} و{convert_hundreds(rest)}"

def number_to_arabic_words(num):
    if num == 0:
        return "صفر دينار"
    parts = []
    num_str = str(num)
    groups = []
    while num_str:
        groups.insert(0, num_str[-3:].zfill(3))
        num_str = num_str[:-3]

    for i, g in enumerate(groups):
        n = int(g)
        if n == 0:
            continue
        text = convert_hundreds(n)
        scale = scales[len(groups) - i - 1]
        if scale:
            if n == 2:
                if scale == "ألف":
                    text = "ألفان"
                else:
                    text = scale + "ان"
            elif 3 <= n <= 10:
                if scale == "ألف":
                    text += " آلاف"
                else:
                    text += f" {scale}ات"
            else:
                text += f" {scale}"
        parts.append(text)

    final_text = " و".join(parts)

    # إضافة كلمة دينار بصيغة نحوية صحيحة
    if num == 1:
        final_text += " دينار واحد"
    elif num == 2:
        final_text += " ديناران"
    elif 3 <= num <= 10:
        final_text += " دنانير"
    else:
        final_text += " دينارًا"

    return final_text

# =========================
# واجهة Streamlit
# =========================
num_input = st.text_input("أدخل المبلغ بالأرقام", placeholder="مثلاً: 1250345")

if st.button("تحويل إلى كتابة"):
    if num_input.strip().isdigit():
        num = int(num_input)
        if num < 0:
            st.error("الرجاء إدخال رقم موجب فقط.")
        else:
            result = number_to_arabic_words(num)
            st.text_area("النتيجة:", result, height=120)
            st.button("📋 نسخ النص", on_click=lambda: st.session_state.update({"_copy": result}))
    else:
        st.error("الرجاء إدخال رقم صحيح فقط.")