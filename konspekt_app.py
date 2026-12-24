import streamlit as st
import json
import os
import random
from datetime import datetime, date
from io import BytesIO
import hashlib

# ====================== НАСТРОЙКИ ======================
st.set_page_config(
    page_title="Конспект + Тест",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ====================== СТИЛИ ======================
def apply_theme(theme: str):
    dark = theme == "Тёмная"
    
    if dark:
        bg = "#0f1117"
        sidebar_bg = "#161b22"
        card_bg = "#1c2128"
        card_border = "#30363d"
        text = "#e6edf3"
        text_secondary = "#8b949e"
        accent = "#3b82f6"
        accent_hover = "#2563eb"
        input_bg = "#0d1117"
        header_grad = "linear-gradient(135deg, #1a1f2e, #161b22)"
    else:
        bg = "#f0f2f5"
        sidebar_bg = "#ffffff"
        card_bg = "#ffffff"
        card_border = "#e5e7eb"
        text = "#111827"
        text_secondary = "#6b7280"
        accent = "#2563eb"
        accent_hover = "#1d4ed8"
        input_bg = "#ffffff"
        header_grad = "linear-gradient(135deg, #eff6ff, #dbeafe)"
    
    st.markdown(f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
    
    html, body, [class*="css"] {{
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    }}
    
    .stApp {{
        background-color: {bg};
        color: {text};
    }}
    
    section[data-testid="stSidebar"] {{
        background-color: {sidebar_bg} !important;
        border-right: 1px solid {card_border};
    }}
    section[data-testid="stSidebar"] * {{
        color: {text} !important;
    }}
    
    h1, h2, h3, h4 {{
        color: {text} !important;
        font-weight: 700 !important;
    }}
    
    p, span, label, .stMarkdown, .stMarkdown p {{
        color: {text} !important;
    }}
    
    .main-header {{
        background: {header_grad};
        padding: 1.4rem 1.6rem;
        border-radius: 16px;
        margin-bottom: 1.5rem;
        border: 1px solid {card_border};
    }}
    .main-header h1 {{
        margin: 0;
        font-size: 1.7rem;
        font-weight: 700;
        color: {text} !important;
    }}
    .main-header p {{
        margin: 0.3rem 0 0 0;
        color: {text_secondary} !important;
        font-size: 0.95rem;
    }}
    
    .metric-card {{
        background: {card_bg};
        border: 1px solid {card_border};
        border-radius: 14px;
        padding: 1.2rem 1.4rem;
        height: 100%;
    }}
    .metric-value {{
        font-size: 1.8rem;
        font-weight: 700;
        color: {text};
        margin: 0.3rem 0;
    }}
    .metric-label {{
        font-size: 0.85rem;
        color: {text_secondary};
        font-weight: 500;
    }}
    
    .card {{
        background: {card_bg};
        border: 1px solid {card_border};
        border-radius: 14px;
        padding: 1.3rem;
        margin-bottom: 1rem;
    }}
    
    .stButton > button {{
        border-radius: 10px !important;
        font-weight: 600 !important;
        padding: 0.6rem 1.3rem !important;
        min-height: 46px !important;
        font-size: 0.95rem !important;
        border: none !important;
    }}
    .stButton > button[kind="primary"] {{
        background: {accent} !important;
        color: white !important;
    }}
    .stButton > button[kind="primary"]:hover {{
        background: {accent_hover} !important;
    }}
    
    .stTextInput input, .stTextArea textarea, .stSelectbox > div > div {{
        background-color: {input_bg} !important;
        color: {text} !important;
        border: 1px solid {card_border} !important;
        border-radius: 10px !important;
    }}
    
    .category-tag {{
        display: inline-block;
        background: {accent}22;
        color: {accent};
        padding: 0.25rem 0.75rem;
        border-radius: 20px;
        font-size: 0.78rem;
        font-weight: 600;
        margin-right: 0.3rem;
    }}
    
    .grade-box {{
        display: inline-block;
        padding: 0.4rem 1rem;
        border-radius: 8px;
        font-weight: 700;
        font-size: 1.05rem;
    }}
    .grade-5 {{ background: #dcfce7; color: #166534; }}
    .grade-4 {{ background: #dbeafe; color: #1e40af; }}
    .grade-3 {{ background: #fef9c3; color: #854d0e; }}
    .grade-2 {{ background: #fee2e2; color: #991b1b; }}
    
    button[data-baseweb="tab"] {{
        font-weight: 600 !important;
        font-size: 0.95rem !important;
    }}
    
    @media (max-width: 768px) {{
        .main-header h1 {{ font-size: 1.4rem !important; }}
        .metric-value {{ font-size: 1.5rem !important; }}
        .stButton > button {{
            width: 100% !important;
            min-height: 50px !important;
        }}
        div[data-testid="column"] {{
            width: 100% !important;
            flex: 1 1 100% !important;
            min-width: 100% !important;
        }}
        .block-container {{
            padding-left: 0.7rem !important;
            padding-right: 0.7rem !important;
        }}
    }}
    
    .block-container {{
        padding-top: 1.2rem;
        max-width: 1200px;
    }}
    </style>
    """, unsafe_allow_html=True)

# ====================== ДАННЫЕ ======================
DATA_FILE = "konspekt_data.json"

def load_data():
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except:
            pass
    return {
        "categories": ["Общее", "История", "Математика", "Физика", "Биология", "Другое"],
        "notes": [],
        "quizzes": [],
        "exam_results": [],
        "test_results": []
    }

def save_data(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

if "data" not in st.session_state:
    st.session_state.data = load_data()
if "theme" not in st.session_state:
    st.session_state.theme = "Светлая"
if "length" not in st.session_state:
    st.session_state.length = "Средний"
if "api_key" not in st.session_state:
    st.session_state.api_key = ""
if "provider" not in st.session_state:
    st.session_state.provider = "Groq (бесплатно)"

# ====================== ПРОВАЙДЕРЫ ======================
PROVIDERS = {
    "Groq (бесплатно)": {
        "base_url": "https://api.groq.com/openai/v1",
        "model": "llama-3.3-70b-versatile",
        "help": "Полностью бесплатно. Ключ: console.groq.com"
    },
    "DeepSeek": {
        "base_url": "https://api.deepseek.com",
        "model": "deepseek-chat",
        "help": "Есть бесплатный лимит. Ключ: platform.deepseek.com"
    },
    "Grok (xAI)": {
        "base_url": "https://api.x.ai/v1",
        "model": "grok-3",
        "help": "Ключ: console.x.ai"
    },
    "OpenAI": {
        "base_url": "https://api.openai.com/v1",
        "model": "gpt-4o-mini",
        "help": "Ключ: platform.openai.com"
    }
}

def generate_with_llm(prompt: str, api_key: str, provider: str, max_tokens: int = 2500, temperature: float = 0.4) -> str:
    try:
        from openai import OpenAI
        conf = PROVIDERS.get(provider, PROVIDERS["Groq (бесплатно)"])
        client = OpenAI(api_key=api_key, base_url=conf["base_url"])
        response = client.chat.completions.create(
            model=conf["model"],
            messages=[
                {"role": "system", "content": "Ты опытный преподаватель. Отвечай только на русском. Будь чётким и структурированным."},
                {"role": "user", "content": prompt}
            ],
            temperature=temperature,
            max_tokens=max_tokens
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        return f"Ошибка генерации: {str(e)}\n\nПроверь API-ключ и выбранный сервис."

def make_summary(text: str, length: str, api_key: str, provider: str) -> str:
    length_map = {
        "Короткий": "очень короткий (5–8 предложений, только главное)",
        "Средний": "средний (1–1.5 страницы, структурированный)",
        "Подробный": "подробный (2–3 страницы, с примерами)"
    }
    prompt = f"""Сделай конспект в стиле ответа на экзаменационный билет.

Требования:
- Формат: как устный ответ студента
- Длина: {length_map.get(length, "средний")}
- Структура: введение → основные пункты → вывод
- Язык: русский
- Ключевые термины: **термин**
- Сразу по делу

Материал:
{text[:14000]}
"""
    return generate_with_llm(prompt, api_key, provider, max_tokens=3000)

def make_quiz(text: str, api_key: str, provider: str, num_questions: int = 6) -> list:
    prompt = f"""Создай тест из {num_questions} вопросов.

Формат — СТРОГО JSON:
[
  {{
    "question": "Текст",
    "options": ["A", "B", "C", "D"],
    "correct": 0,
    "explanation": "Объяснение"
  }}
]

Материал:
{text[:11000]}
"""
    raw = generate_with_llm(prompt, api_key, provider, max_tokens=2200, temperature=0.35)
    try:
        raw = raw.replace("```json", "").replace("```", "").strip()
        start = raw.find("[")
        end = raw.rfind("]") + 1
        if start >= 0 and end > start:
            raw = raw[start:end]
        return json.loads(raw)
    except:
        return [{"question": "Ошибка генерации теста", "options": ["Ок"], "correct": 0, "explanation": ""}]

def generate_exam_questions(notes_texts: list, num: int, difficulty: str, api_key: str, provider: str) -> list:
    combined = "\n\n---\n\n".join(notes_texts[:8])
    prompt = f"""Составь экзамен из {num} вопросов. Сложность: {difficulty}.

Формат — СТРОГО JSON:
[
  {{
    "question": "Текст",
    "options": ["A", "B", "C", "D"],
    "correct": 0,
    "explanation": "Объяснение"
  }}
]

Материалы:
{combined[:16000]}
"""
    raw = generate_with_llm(prompt, api_key, provider, max_tokens=2800, temperature=0.45)
    try:
        raw = raw.replace("```json", "").replace("```", "").strip()
        start = raw.find("[")
        end = raw.rfind("]") + 1
        if start >= 0 and end > start:
            raw = raw[start:end]
        return json.loads(raw)
    except:
        return []

def extract_text_from_file(uploaded) -> str:
    name = uploaded.name.lower()
    data = uploaded.read()
    try:
        if name.endswith(".txt"):
            return data.decode("utf-8", errors="ignore")
        elif name.endswith(".pdf"):
            from pypdf import PdfReader
            reader = PdfReader(BytesIO(data))
            return "\n\n".join([p.extract_text() or "" for p in reader.pages])
        elif name.endswith(".docx"):
            from docx import Document
            doc = Document(BytesIO(data))
            return "\n".join([p.text for p in doc.paragraphs if p.text.strip()])
    except Exception as e:
        st.error(f"Ошибка: {e}")
    return ""

def get_grade(percent: int):
    if percent >= 90:
        return "5 (Отлично)", "grade-5"
    elif percent >= 75:
        return "4 (Хорошо)", "grade-4"
    elif percent >= 60:
        return "3 (Удовл.)", "grade-3"
    else:
        return "2 (Неуд.)", "grade-2"

# ====================== ИНТЕРФЕЙС ======================
apply_theme(st.session_state.theme)

st.markdown("""
<div class="main-header">
    <h1>📚 Конспект + Тест</h1>
    <p>Материал → конспект как ответ на билет → тест → статистика и экзамен</p>
</div>
""", unsafe_allow_html=True)

with st.sidebar:
    st.markdown("### ⚙️ Настройки")
    
    theme = st.radio("Тема", ["Светлая", "Тёмная"],
                     index=0 if st.session_state.theme == "Светлая" else 1, horizontal=True)
    if theme != st.session_state.theme:
        st.session_state.theme = theme
        st.rerun()
    
    st.session_state.length = st.select_slider(
        "Длина конспекта",
        options=["Короткий", "Средний", "Подробный"],
        value=st.session_state.length
    )
    
    st.divider()
    st.markdown("### 🤖 Нейросеть")
    
    provider = st.selectbox("Провайдер", list(PROVIDERS.keys()),
                            index=list(PROVIDERS.keys()).index(st.session_state.provider) if st.session_state.provider in PROVIDERS else 0)
    st.session_state.provider = provider
    st.caption(PROVIDERS[provider]["help"])
    
    api_key = st.text_input("API-ключ", value=st.session_state.api_key, type="password", placeholder="gsk_... или sk-...")
    st.session_state.api_key = api_key
    
    st.divider()
    st.markdown("### 🎵 Музыка для учёбы")
    
    music_choice = st.selectbox(
        "Фоновая музыка",
        [
            "Выключено",
            "Lo-fi для учёбы",
            "Спокойный джаз",
            "Природа / Дождь",
            "Классика (фокус)"
        ]
    )
    
    music_embeds = {
        "Lo-fi для учёбы": "https://www.youtube.com/embed/jfKfPfyJRdk?autoplay=0",
        "Спокойный джаз": "https://www.youtube.com/embed/Dx5qFachd3A?autoplay=0",
        "Природа / Дождь": "https://www.youtube.com/embed/mPZkdG2P2I4?autoplay=0",
        "Классика (фокус)": "https://www.youtube.com/embed/jgpJXquGZbU?autoplay=0"
    }
    
    if music_choice != "Выключено":
        st.markdown(f"""
        <iframe width="100%" height="120" src="{music_embeds[music_choice]}" 
        title="Music" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" 
        allowfullscreen style="border-radius:10px; margin-top:8px;"></iframe>
        """, unsafe_allow_html=True)
        st.caption("Музыка играет в фоне. Можно свернуть.")
    
    st.divider()
    st.markdown("### 📁 Категории")
    new_cat = st.text_input("Новая категория", placeholder="Химия...")
    if st.button("➕ Добавить", use_container_width=True) and new_cat.strip():
        cat = new_cat.strip()
        if cat not in st.session_state.data["categories"]:
            st.session_state.data["categories"].append(cat)
            save_data(st.session_state.data)
            st.rerun()
    
    for cat in st.session_state.data["categories"]:
        st.markdown(f"<span class='category-tag'>{cat}</span>", unsafe_allow_html=True)

tab1, tab2, tab3, tab4, tab5 = st.tabs(["📝 Новый", "📖 Конспекты", "🧪 Тесты", "📊 Статистика", "📅 Экзамен"])

# ----- ВКЛАДКА 1 -----
with tab1:
    st.markdown("#### Новый материал")
    
    input_method = st.radio("Способ", ["Текст", "PDF / DOCX / TXT"], horizontal=True, label_visibility="collapsed")
    material_text = ""
    
    if input_method == "Текст":
        material_text = st.text_area("Вставь текст", height=200, placeholder="Текст лекции...")
    else:
        uploaded = st.file_uploader("Файл", type=["pdf", "docx", "txt"])
        if uploaded:
            with st.spinner("Читаю..."):
                material_text = extract_text_from_file(uploaded)
            if material_text:
                st.success(f"Готово · {len(material_text):,} символов")
                with st.expander("Предпросмотр"):
                    st.text(material_text[:1800] + ("..." if len(material_text) > 1800 else ""))
    
    c1, c2 = st.columns(2)
    with c1:
        category = st.selectbox("Категория", st.session_state.data["categories"])
    with c2:
        title = st.text_input("Название", placeholder="Автоматически")
    
    if st.button("🚀 Сделать конспект + тест", type="primary", use_container_width=True):
        if not material_text.strip():
            st.warning("Добавь материал")
        elif not st.session_state.api_key:
            st.warning("Введи API-ключ слева")
        else:
            with st.spinner("Пишу конспект..."):
                summary = make_summary(material_text, st.session_state.length, st.session_state.api_key, st.session_state.provider)
            with st.spinner("Составляю тест..."):
                quiz = make_quiz(material_text, st.session_state.api_key, st.session_state.provider)
            
            note_id = hashlib.md5(f"{datetime.now()}{random.random()}".encode()).hexdigest()[:10]
            note = {
                "id": note_id,
                "title": title.strip() or f"Конспект {datetime.now().strftime('%d.%m.%Y %H:%M')}",
                "category": category,
                "summary": summary,
                "source_preview": material_text[:400],
                "created": datetime.now().isoformat(),
                "length": st.session_state.length
            }
            quiz_entry = {
                "id": note_id,
                "title": note["title"],
                "category": category,
                "questions": quiz,
                "created": datetime.now().isoformat()
            }
            st.session_state.data["notes"].insert(0, note)
            st.session_state.data["quizzes"].insert(0, quiz_entry)
            save_data(st.session_state.data)
            
            st.success("Сохранено!")
            st.balloons()
            
            st.markdown("---")
            st.markdown(f"### {note['title']}")
            st.markdown(f"<span class='category-tag'>{category}</span>", unsafe_allow_html=True)
            st.markdown(summary)
            
            st.markdown("### 🧪 Тест")
            answers = {}
            for i, q in enumerate(quiz):
                st.markdown(f"**{i+1}. {q['question']}**")
                ans = st.radio(f"q{i}", q["options"], key=f"n_{note_id}_{i}", label_visibility="collapsed")
                answers[i] = q["options"].index(ans) if ans in q["options"] else -1
            
            if st.button("Проверить и оценить", key=f"chk_n_{note_id}", use_container_width=True):
                correct = sum(1 for i, q in enumerate(quiz) if answers.get(i) == q["correct"])
                total = len(quiz)
                percent = round(correct / total * 100) if total else 0
                grade, gclass = get_grade(percent)
                
                st.session_state.data.setdefault("test_results", []).append({
                    "date": datetime.now().isoformat(),
                    "title": note["title"],
                    "correct": correct,
                    "total": total,
                    "percent": percent,
                    "grade": grade
                })
                save_data(st.session_state.data)
                
                st.markdown(f"""
                <div class="card" style="text-align:center;">
                    <div style="font-size:2.2rem;font-weight:700;">{percent}%</div>
                    <div class="grade-box {gclass}">{grade}</div>
                    <div style="margin-top:0.5rem;opacity:0.7;">{correct} из {total}</div>
                </div>
                """, unsafe_allow_html=True)
                
                for i, q in enumerate(quiz):
                    if answers.get(i) == q["correct"]:
                        st.success(f"✅ {i+1}. Верно")
                    else:
                        st.error(f"❌ {i+1}. Правильно: **{q['options'][q['correct']]}**")
                    if q.get("explanation"):
                        st.caption(q["explanation"])

# ----- ВКЛАДКА 2 -----
with tab2:
    st.markdown("#### Мои конспекты")
    if not st.session_state.data["notes"]:
        st.info("Пока нет конспектов.")
    else:
        sc, fc = st.columns([2, 1])
        with sc:
            search = st.text_input("🔍 Поиск", placeholder="Поиск...", label_visibility="collapsed")
        with fc:
            fcat = st.selectbox("Категория", ["Все"] + st.session_state.data["categories"], label_visibility="collapsed")
        
        notes = st.session_state.data["notes"]
        if fcat != "Все":
            notes = [n for n in notes if n["category"] == fcat]
        if search.strip():
            q = search.lower()
            notes = [n for n in notes if q in n["title"].lower() or q in n.get("summary", "").lower()]
        
        st.caption(f"Найдено: {len(notes)}")
        
        for note in notes:
            with st.expander(f"📄 {note['title']} · {note['category']} · {note['created'][:10]}"):
                st.markdown(f"<span class='category-tag'>{note['category']}</span> · {note.get('length','Средний')}", unsafe_allow_html=True)
                st.markdown(note["summary"])
                c1, c2 = st.columns(2)
                with c1:
                    if st.button("🗑️ Удалить", key=f"d_{note['id']}", use_container_width=True):
                        st.session_state.data["notes"] = [n for n in st.session_state.data["notes"] if n["id"] != note["id"]]
                        st.session_state.data["quizzes"] = [q for q in st.session_state.data["quizzes"] if q["id"] != note["id"]]
                        save_data(st.session_state.data)
                        st.rerun()
                with c2:
                    cats = st.session_state.data["categories"]
                    idx = cats.index(note["category"]) if note["category"] in cats else 0
                    new_c = st.selectbox("Переместить", cats, index=idx, key=f"m_{note['id']}")
                    if new_c != note["category"]:
                        note["category"] = new_c
                        for qz in st.session_state.data["quizzes"]:
                            if qz["id"] == note["id"]:
                                qz["category"] = new_c
                        save_data(st.session_state.data)
                        st.rerun()

# ----- ВКЛАДКА 3 -----
with tab3:
    st.markdown("#### Все тесты")
    if not st.session_state.data["quizzes"]:
        st.info("Тестов пока нет.")
    else:
        for quiz in st.session_state.data["quizzes"]:
            with st.expander(f"🧪 {quiz['title']} · {len(quiz['questions'])} вопр."):
                user_ans = {}
                for i, q in enumerate(quiz["questions"]):
                    st.markdown(f"**{i+1}. {q['question']}**")
                    ans = st.radio(" ", q["options"], key=f"t_{quiz['id']}_{i}", label_visibility="collapsed")
                    user_ans[i] = q["options"].index(ans) if ans in q["options"] else -1
                
                if st.button("Проверить и оценить", key=f"ct_{quiz['id']}", use_container_width=True):
                    correct = sum(1 for i, q in enumerate(quiz["questions"]) if user_ans.get(i) == q["correct"])
                    total = len(quiz["questions"])
                    percent = round(correct / total * 100) if total else 0
                    grade, gclass = get_grade(percent)
                    
                    st.session_state.data.setdefault("test_results", []).append({
                        "date": datetime.now().isoformat(),
                        "title": quiz["title"],
                        "correct": correct,
                        "total": total,
                        "percent": percent,
                        "grade": grade
                    })
                    save_data(st.session_state.data)
                    
                    st.markdown(f"""
                    <div class="card" style="text-align:center;">
                        <div style="font-size:2rem;font-weight:700;">{percent}%</div>
                        <div class="grade-box {gclass}">{grade}</div>
                    </div>
                    """, unsafe_allow_html=True)

# ----- ВКЛАДКА 4 -----
with tab4:
    st.markdown("#### 📊 Статистика")
    
    notes = st.session_state.data["notes"]
    quizzes = st.session_state.data["quizzes"]
    results = st.session_state.data.get("test_results", [])
    exams = st.session_state.data.get("exam_results", [])
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">Конспектов</div>
            <div class="metric-value">{len(notes)}</div>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">Тестов</div>
            <div class="metric-value">{len(quizzes)}</div>
        </div>
        """, unsafe_allow_html=True)
    with col3:
        avg = round(sum(r["percent"] for r in results) / len(results)) if results else 0
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">Средний балл</div>
            <div class="metric-value">{avg}%</div>
        </div>
        """, unsafe_allow_html=True)
    with col4:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">Экзаменов</div>
            <div class="metric-value">{len(exams)}</div>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("")
    
    if notes:
        st.markdown("##### По категориям")
        cat_count = {}
        for n in notes:
            cat_count[n["category"]] = cat_count.get(n["category"], 0) + 1
        for cat, cnt in sorted(cat_count.items(), key=lambda x: -x[1]):
            st.progress(cnt / max(len(notes), 1), text=f"{cat}: {cnt}")
    
    if results:
        st.markdown("##### Последние результаты")
        for r in reversed(results[-8:]):
            grade, gclass = get_grade(r["percent"])
            st.markdown(f"""
            <div style="display:flex;justify-content:space-between;align-items:center;padding:0.7rem 0;border-bottom:1px solid #e5e7eb;">
                <div>
                    <strong>{r['title'][:45]}</strong><br>
                    <small style="opacity:0.6;">{r['date'][:10]}</small>
                </div>
                <div class="grade-box {gclass}" style="font-size:0.9rem;">{r['percent']}% · {grade}</div>
            </div>
            """, unsafe_allow_html=True)

# ----- ВКЛАДКА 5 -----
with tab5:
    st.markdown("#### 📅 Месячный экзамен")
    
    today = date.today()
    current_month = today.strftime("%Y-%m")
    month_notes = [n for n in st.session_state.data["notes"] if n["created"].startswith(current_month)]
    month_quizzes = [q for q in st.session_state.data["quizzes"] if q["created"].startswith(current_month)]
    total_q = sum(len(q["questions"]) for q in month_quizzes)
    
    st.info(f"**{today.strftime('%B %Y')}** · Конспектов: {len(month_notes)} · Вопросов: {total_q}")
    
    if not month_notes:
        st.warning("За этот месяц пока нет материалов.")
    else:
        c1, c2 = st.columns(2)
        with c1:
            mode = st.selectbox("Режим", ["Случайные из старых тестов", "Новые вопросы от нейросети"])
        with c2:
            difficulty = st.selectbox("Сложность", ["Лёгкая", "Средняя", "Сложная", "Смешанная"], index=3)
        
        max_q = 20 if "Новые" in mode else min(25, total_q) if total_q else 10
        num = st.slider("Количество вопросов", 5, max_q, min(10, max_q))
        
        if st.button("🎓 Начать экзамен", type="primary", use_container_width=True):
            if "Новые" in mode and not st.session_state.api_key:
                st.error("Нужен API-ключ")
            else:
                with st.spinner("Готовлю экзамен..."):
                    if "Новые" in mode:
                        texts = [n["summary"] for n in month_notes]
                        exam_qs = generate_exam_questions(texts, num, difficulty, st.session_state.api_key, st.session_state.provider)
                    else:
                        all_qs = []
                        for qz in month_quizzes:
                            for q in qz["questions"]:
                                all_qs.append({**q, "from": qz["title"]})
                        exam_qs = random.sample(all_qs, min(num, len(all_qs))) if all_qs else []
                
                if exam_qs:
                    st.session_state.exam_questions = exam_qs
                    st.session_state.exam_started = True
                    st.rerun()
    
    if st.session_state.get("exam_started") and st.session_state.get("exam_questions"):
        st.markdown("---")
        st.markdown("### Экзамен")
        exam_ans = {}
        for i, q in enumerate(st.session_state.exam_questions):
            st.markdown(f"**{i+1}. {q['question']}**")
            if q.get("from"):
                st.caption(f"Из: {q['from']}")
            ans = st.radio(" ", q["options"], key=f"e_{i}", label_visibility="collapsed")
            exam_ans[i] = q["options"].index(ans) if ans in q["options"] else -1
        
        if st.button("Сдать экзамен", type="primary", use_container_width=True):
            correct = sum(1 for i, q in enumerate(st.session_state.exam_questions) if exam_ans.get(i) == q["correct"])
            total = len(st.session_state.exam_questions)
            percent = round(correct / total * 100) if total else 0
            grade, gclass = get_grade(percent)
            
            st.session_state.data["exam_results"].append({
                "date": datetime.now().isoformat(),
                "correct": correct,
                "total": total,
                "percent": percent,
                "grade": grade
            })
            save_data(st.session_state.data)
            
            st.balloons()
            st.markdown(f"""
            <div class="card" style="text-align:center;">
                <div style="font-size:2.4rem;font-weight:700;">{percent}%</div>
                <div class="grade-box {gclass}">{grade}</div>
                <div style="margin-top:0.4rem;">{correct} из {total}</div>
            </div>
            """, unsafe_allow_html=True)
            
            for i, q in enumerate(st.session_state.exam_questions):
                if exam_ans.get(i) == q["correct"]:
                    st.success(f"✅ {i+1}")
                else:
                    st.error(f"❌ {i+1}. Правильно: **{q['options'][q['correct']]}**")
                if q.get("explanation"):
                    st.caption(q["explanation"])
            
            if st.button("Закрыть", use_container_width=True):
                st.session_state.exam_started = False
                st.session_state.exam_questions = []
                st.rerun()
    
    if st.session_state.data.get("exam_results"):
        st.markdown("---")
        st.markdown("#### История экзаменов")
        for r in reversed(st.session_state.data["exam_results"][-6:]):
            st.markdown(f"- **{r['date'][:10]}** → {r['percent']}% · {r.get('grade', '')}")

st.markdown("---")
st.caption("На телефоне открой меню ☰ слева. Рекомендуется провайдер Groq — он бесплатный.")
