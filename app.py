import streamlit as st

# ==========================================
# 1. НАСТРОЙКИ СТРАНИЦЫ
# ==========================================

st.set_page_config(
    page_title="PassCheck | Cyber Security",
    page_icon="🔐",
    layout="centered"
)

# ==========================================
# 2. CYBER-ДИЗАЙН
# ==========================================

st.markdown("""
<style>

.stApp {
    background: linear-gradient(135deg, #050b0a, #0b1714, #07100e);
    color: #e6fff2;
}

.block-container {
    max-width: 850px;
    padding-top: 2rem;
}

h1, h2, h3 {
    color: #39ff88 !important;
    font-family: monospace;
}

p, label, .stMarkdown {
    color: #d0e8dc;
}

.stTextInput input,
.stNumberInput input {
    background-color: #101f1b !important;
    color: #39ff88 !important;
    border: 1px solid #1e9e61 !important;
    border-radius: 8px;
}

.stButton button {
    background-color: #39ff88;
    color: #06120c;
    border: none;
    border-radius: 8px;
    font-weight: bold;
    width: 100%;
    transition: 0.3s;
}

.stButton button:hover {
    background-color: #19cc68;
    color: white;
    box-shadow: 0 0 15px #39ff88;
}

div[data-testid="stAlert"] {
    background-color: #10251c;
    border-radius: 10px;
}

div[data-testid="stMetric"] {
    background-color: #101f1b;
    border: 1px solid #1e9e61;
    padding: 15px;
    border-radius: 10px;
}

hr {
    border-color: #1e9e61;
}

.result-card {
    background: #101f1b;
    border: 1px solid #1e9e61;
    border-radius: 12px;
    padding: 18px;
    margin: 10px 0;
}

.footer {
    color: #658477;
    text-align: center;
    font-size: 12px;
    margin-top: 35px;
}

</style>
""", unsafe_allow_html=True)

# ==========================================
# 3. ЗАГОЛОВОК
# ==========================================

st.markdown(
    "<h1 style='text-align:center;'>🔐 PassCheck</h1>",
    unsafe_allow_html=True
)

st.markdown(
    "<p style='text-align:center; color:#39ff88;'>"
    "CYBER SECURITY PASSWORD ANALYZER"
    "</p>",
    unsafe_allow_html=True
)

st.divider()

st.write(
    "Проверьте пароль и узнайте, насколько он устойчив "
    "к распространённым ошибкам и простым комбинациям."
)

# ==========================================
# 4. БАЗА СЛАБЫХ ПАРОЛЕЙ
# ==========================================

WEAK_PASSWORDS = {
    "123456",
    "12345678",
    "123456789",
    "qwerty",
    "password",
    "admin",
    "111111",
    "qwerty123",
    "пароль",
    "йцукен",
}

# ==========================================
# 5. ФУНКЦИИ ПРОВЕРКИ
# ==========================================

def has_repeated_chars(pwd, max_repeats=3):
    """Проверяет одинаковые символы подряд."""

    for i in range(len(pwd) - max_repeats + 1):
        part = pwd[i:i + max_repeats]

        if len(set(part)) == 1:
            return True

    return False

def has_sequence(pwd, seq_len=3):
    """Проверяет простые последовательности."""

    sequences = [
        "0123456789",
        "abcdefghijklmnopqrstuvwxyz",
        "qwertyuiop",
        "asdfghjkl",
        "zxcvbnm",
        "абвгдеёжзийклмнопрстуфхцчшщъыьэюя",
        "йцукенгшщзхъ",
        "фывапролджэ",
        "ячсмитьбю",
    ]

    low = pwd.lower()

    for i in range(len(low) - seq_len + 1):
        part = low[i:i + seq_len]

        for seq in sequences:
            if part in seq or part in seq[::-1]:
                return True

    return False

def analyze_password(pwd, min_length):
    """Анализирует пароль и возвращает результаты."""

    checks = []

    checks.append((
        "Длина пароля",
        len(pwd) >= min_length,
        f"Минимальная длина — {min_length} символов."
    ))

    checks.append((
        "Заглавные и строчные буквы",
        any(c.isupper() for c in pwd)
        and any(c.islower() for c in pwd),
        "Используйте буквы разного регистра."
    ))

    checks.append((
        "Цифры",
        any(c.isdigit() for c in pwd),
        "Добавьте хотя бы одну цифру."
    ))

    checks.append((
        "Специальные символы",
        any(not c.isalnum() for c in pwd),
        "Добавьте специальные символы,например !, @ или #."
    ))

    checks.append((
        "Повторения символов",
        not has_repeated_chars(pwd),
        "Избегайте трёх и более одинаковых символов подряд."
    ))

    checks.append((
        "Последовательности",
        not has_sequence(pwd),
        "Не используйте простые последовательности вроде 123 или abc."
    ))

    checks.append((
        "Популярные слабые пароли",
        pwd.lower() not in WEAK_PASSWORDS,
        "Не используйте распространённые пароли."
    ))

    return checks

# ==========================================
# 6. ПОЛЕ ВВОДА
# ==========================================

st.subheader("01 / Настройки проверки")

min_length = st.number_input(
    "Минимальная длина пароля:",
    min_value=1,
    max_value=128,
    value=12,
    step=1
)

show_password = st.checkbox("Показать пароль при вводе")

password = st.text_input(
    "Введите пароль:",
    type="default" if show_password else "password",
    placeholder="Введите пароль для анализа..."
)

st.caption("Пароль анализируется локально в рамках приложения.")

# ==========================================
# 7. АНАЛИЗ ПАРОЛЯ
# ==========================================

if st.button("🔍 ПРОВЕРИТЬ ПАРОЛЬ"):

    if not password:
        st.warning("Сначала введите пароль.")

    else:
        results = analyze_password(password, min_length)

        score = sum(1 for name, passed, tip in results if passed)

        st.divider()

        st.subheader("02 / Результаты анализа")

        # Определение уровня надёжности

        if score == 7:
            level = "ВЫСОКИЙ"
            color = "#39ff88"
            message = "Все предусмотренные проверки пройдены."

        elif score >= 5:
            level = "СРЕДНИЙ"
            color = "#ffc857"
            message = "Есть несколько параметров, которые стоит улучшить."

        else:
            level = "НИЗКИЙ"
            color = "#ff5555"
            message = "Пароль нуждается в улучшении."

        # Карточка результата

        st.markdown(
            f"""
            <div class="result-card">
                <h2 style="text-align:center; color:{color};">
                    {level}
                </h2>
                <h1 style="text-align:center; color:{color};">
                    {score} / 7
                </h1>
                <p style="text-align:center;">
                    {message}
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

        # Индикатор

        st.progress(score / 7)

        # Результаты отдельных проверок

        st.subheader("03 / Проверка критериев")

        for name, passed, tip in results:

            if passed:
                st.success(f"✓ {name} — пройдена")
            else:
                st.error(f"✗ {name} — не пройдена")

        # Рекомендации

        st.subheader("04 / Рекомендации")

        recommendations = [
            tip for name, passed, tip in results if not passed
        ]

        if recommendations:
            for recommendation in recommendations:
                st.write(f"• {recommendation}")
        else:
            st.success("Все предусмотренные критерии выполнены!")

        st.caption(
            "Оценка является учебной и не гарантирует "
            "защиту от всех способов подбора паролей."
        )

# ==========================================
# 8. ПОДВАЛ САЙТА
# ==========================================

st.markdown("""
<div class="footer">
    PASSCHECK | CYBER SECURITY PROJECT
    <br
  Educational password analysis tool
</div>
""", unsafe_allow_html=True)