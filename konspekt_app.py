import streamlit as st
import json
import os
import random
import re
from datetime import datetime, date
from io import BytesIO
import hashlib
from urllib.parse import quote_plus

st.set_page_config(
    page_title="Конспект + Тест",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ====================== ЦВЕТОВАЯ ГАММА ======================
# #0F2A1D  #375534  #6B9071  #AEC3B0  #E3EED4

def apply_theme(theme: str):
    dark = theme == "Тёмная"
    
    if dark:
        bg = "#0F2A1D"
        sidebar_bg = "#0F2A1D"
        card_bg = "#375534"
        card_border = "#6B9071"
        text = "#E3EED4"
        text_secondary = "#AEC3B0"
        accent = "#AEC3B0"
        accent_hover = "#E3EED4"
        input_bg = "#375534"
        header_grad = "linear-gradient(135deg, #0F2A1D, #375534)"
        tag_bg = "#6B9071"
        tag_text = "#E3EED4"
    else:
        bg = "#E3EED4"
        sidebar_bg = "#F5F9F0"
        card_bg = "#FFFFFF"
        card_border = "#AEC3B0"
        text = "#0F2A1D"
        text_secondary = "#375534"
        accent = "#375534"
        accent_hover = "#0F2A1D"
        input_bg = "#FFFFFF"
        header_grad = "linear-gradient(135deg, #AEC3B0, #E3EED4)"
        tag_bg = "#AEC3B0"
        tag_text = "#0F2A1D"
    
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
        border-radius: 18px;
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
        border-radius: 16px;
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
        border-radius: 16px;
        padding: 1.3rem;
        margin-bottom: 1rem;
    }}
    
    .stButton > button {{
        border-radius: 12px !important;
        font-weight: 600 !important;
        padding: 0.65rem 1.3rem !important;
        min-height: 48px !important;
        border: none !important;
        background: {accent} !important;
        color: {"#0F2A1D" if dark else "#E3EED4"} !important;
    }}
    .stButton > button[kind="primary"] {{
        background: {accent} !important;
        color: {"#0F2A1D" if dark else "#E3EED4"} !important;
    }}
    
    .stTextInput input, .stTextArea textarea, .stSelectbox > div > div {{
        background-color: {input_bg} !important;
        color: {text} !important;
        border: 1px solid {card_border} !important;
        border-radius: 12px !important;
    }}
    
    .category-tag {{
        display: inline-block;
        background: {tag_bg};
        color: {tag_text};
        padding: 0.25rem 0.75rem;
        border-radius: 20px;
        font-size: 0.78rem;
        font-weight: 600;
        margin-right: 0.3rem;
    }}
    
    .grade-box {{
        display: inline-block;
        padding: 0.45rem 1.1rem;
        border-radius: 10px;
        font-weight: 700;
        font-size: 1.05rem;
    }}
    .grade-5 {{ background: #AEC3B0; color: #0F2A1D; }}
    .grade-4 {{ background: #6B9071; color: #E3EED4; }}
    .grade-3 {{ background: #375534; color: #E3EED4; }}
    .grade-2 {{ background: #0F2A1D; color: #E3EED4; border: 1px solid #6B9071; }}
    
    .search-link {{
        display: block;
        padding: 0.85rem 1.1rem;
        margin: 0.45rem 0;
        background: {card_bg};
        border: 1px solid {card_border};
        border-radius: 12px;
        text-decoration: none;
        color: {text} !important;
        font-weight: 500;
        transition: 0.15s;
    }}
    .search-link:hover {{
        border-color: {accent};
        background: {tag_bg}33;
    }}
    
    .share-card {{
        background: {card_bg};
        border: 1px solid {card_border};
        border-radius: 14px;
        padding: 1rem 1.2rem;
        margin-bottom: 0.7rem;
    }}
    
    button[data-baseweb="tab"] {{
        font-weight: 600 !important;
    }}
    
    @media (max-width: 768px) {{
        .main-header h1 {{ font-size: 1.4rem !important; }}
        .stButton > button {{
            width: 100% !important;
            min-height: 50px !important;
        }}
        div[data-testid="column"] {{
            width: 100% !important;
            flex: 1 1 100% !important;
            min-width: 100% !important;
        }}
    }}
    
    .block-container {{
        padding-top: 1.2rem;
        max-width: 1100px;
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
        "test_results": [],
        "shared_results": []   # общие результаты для ленты
    }

def save_data(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

if "data" not in st.session_state:
    st.session_state.data = load_data()
if "theme" not in st.session_state:
    st.session_state.theme = "Тёмная"
if "length" not in st.session_state:
    st.session_state.length = "Средний"
if "api_key" not in st.session_state:
    st.session_state.api_key = ""
if "provider" not in st.session_state:
    st.session_state.provider = "Без ИИ (бесплатно)"
if "user_name" not in st.session_state:
    st.session_state.user_name = ""

# ====================== ЛОГИКА БЕЗ ИИ ======================
def local_summary(text: str, length: str) -> str:
    text = re.sub(r'\s+', ' ', text).strip()
    sentences = re.split(r'(?<=[.!?])\s+', text)
    sentences = [s.strip() for s in sentences if len(s.strip()) > 30]
    
    if not sentences:
        return "Не удалось обработать текст."
    
    if length == "Короткий":
        body = sentences[:6]
    elif length == "Подробный":
        body = sentences[:16]
    else:
        body = sentences[:10]
    
    intro = body[0]
    main = body[1:-1] if len(body) > 2 else body[1:]
    conclusion = body[-1] if len(body) > 1 else ""
    
    result = "### Введение\n" + intro + "\n\n"
    if main:
        result += "### Основные положения\n"
        for i, s in enumerate(main, 1):
            result += f"{i}. {s}\n\n"
    if conclusion and conclusion != intro:
        result += "### Вывод\n" + conclusion + "\n"
    
    result += "\n---\n*Создано без ИИ. Можно редактировать.*"
    return result

def local_quiz(text: str, num: int = 6) -> list:
    """Улучшенные вопросы без ИИ"""
    sentences = re.split(r'(?<=[.!?])\s+', text)
    sentences = [s.strip() for s in sentences if 45 < len(s.strip()) < 200]
    
    if len(sentences) < 3:
        return [{
            "question": "Мало текста для теста. Добавь больше материала.",
            "options": ["Понятно"],
            "correct": 0,
            "explanation": ""
        }]
    
    random.shuffle(sentences)
    quiz = []
    
    for sent in sentences[:num]:
        # Тип 1: Верно ли утверждение
        quiz.append({
            "question": f"Верно ли это утверждение?\n\n«{sent}»",
            "options": ["Да, верно", "Нет, неверно", "Частично верно", "Затрудняюсь ответить"],
            "correct": 0,
            "explanation": "Утверждение взято из материала. Проверь по конспекту."
        })
    
    # Добавляем вопросы с пропущенным словом (если получается)
    words_quiz = []
    for sent in sentences:
        words = sent.split()
        if 8 <= len(words) <= 18:
            # Прячем важное слово (длиннее 5 букв)
            candidates = [i for i, w in enumerate(words) if len(re.sub(r'[^\w]', '', w)) > 5]
            if candidates:
                idx = random.choice(candidates)
                secret = re.sub(r'[^\w]', '', words[idx])
                words[idx] = "______"
                question_text = " ".join(words)
                # Генерируем варианты
                options = [secret]
                # Простые отвлекающие
                distractors = ["понятие", "процесс", "значение", "система", "явление", "метод", "результат"]
                for d in distractors:
                    if d.lower() != secret.lower() and len(options) < 4:
                        options.append(d)
                while len(options) < 4:
                    options.append(f"вариант{len(options)}")
                random.shuffle(options)
                correct = options.index(secret)
                
                words_quiz.append({
                    "question": f"Вставьте пропущенное слово:\n\n{question_text}",
                    "options": options,
                    "correct": correct,
                    "explanation": f"Правильный ответ: {secret}"
                })
    
    # Смешиваем
    random.shuffle(words_quiz)
    final = (quiz[:max(2, num//2)] + words_quiz[:num//2])[:num]
    random.shuffle(final)
    return final if final else quiz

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
    if percent >= 90: return "5 (Отлично)", "grade-5"
    if percent >= 75: return "4 (Хорошо)", "grade-4"
    if percent >= 60: return "3 (Удовл.)", "grade-3"
    return "2 (Неуд.)", "grade-2"

def make_summary(text, length, api_key, provider):
    return local_summary(text, length)

def make_quiz(text, api_key, provider, num=6):
    return local_quiz(text, num)

# ====================== ИНТЕРФЕЙС ======================
apply_theme(st.session_state.theme)

st.markdown("""
<div class="main-header">
    <h1>📚 Конспект + Тест</h1>
    <p>Бесплатно · Без ключей · Можно делиться результатами</p>
</div>
""", unsafe_allow_html=True)

# ----- САЙДБАР -----
with st.sidebar:
    st.markdown("### ⚙️ Настройки")
    
    theme = st.radio("Тема", ["Тёмная", "Светлая"],
                     index=0 if st.session_state.theme == "Тёмная" else 1, horizontal=True)
    if theme != st.session_state.theme:
        st.session_state.theme = theme
        st.rerun()
    
    st.session_state.length = st.select_slider(
        "Длина конспекта", ["Короткий", "Средний", "Подробный"],
        value=st.session_state.length
    )
    
    st.divider()
    st.markdown("### 👤 Как тебя зовут?")
    st.caption("Имя будет видно, если поделишься результатом")
    name = st.text_input("Имя", value=st.session_state.user_name, placeholder="Например: Алекс")
    st.session_state.user_name = name.strip()
    
    st.divider()
    st.markdown("### 🎵 Музыка")
    music = st.selectbox("Фон", ["Выключено", "Lo-fi", "Дождь", "Классика"])
    music_map = {
        "Lo-fi": "https://www.youtube.com/embed/jfKfPfyJRdk",
        "Дождь": "https://www.youtube.com/embed/mPZkdG2P2I4",
        "Классика": "https://www.youtube.com/embed/jgpJXquGZbU"
    }
    if music in music_map:
        st.markdown(f'<iframe width="100%" height="110" src="{music_map[music]}" frameborder="0" style="border-radius:12px;"></iframe>', unsafe_allow_html=True)
    
    st.divider()
    st.markdown("### 📁 Категории")
    new_cat = st.text_input("Новая категория", placeholder="Химия...")
    if st.button("➕ Добавить", use_container_width=True) and new_cat.strip():
        if new_cat.strip() not in st.session_state.data["categories"]:
            st.session_state.data["categories"].append(new_cat.strip())
            save_data(st.session_state.data)
            st.rerun()
    for cat in st.session_state.data["categories"]:
        st.markdown(f"<span class='category-tag'>{cat}</span>", unsafe_allow_html=True)

# ----- ВКЛАДКИ -----
tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
    "📝 Новый", "📖 Конспекты", "🧪 Тесты", "🔍 Поиск", "🤝 Лента", "📅 Экзамен"
])

# ====================== 1. НОВЫЙ ======================
with tab1:
    st.markdown("#### Новый материал")
    
    input_method = st.radio("Способ", ["Текст", "PDF / DOCX / TXT"], horizontal=True, label_visibility="collapsed")
    material_text = ""
    
    if input_method == "Текст":
        material_text = st.text_area("Вставь текст", height=200, placeholder="Текст лекции или параграфа...")
    else:
        uploaded = st.file_uploader("Файл", type=["pdf", "docx", "txt"])
        if uploaded:
            with st.spinner("Читаю..."):
                material_text = extract_text_from_file(uploaded)
            if material_text:
                st.success(f"Готово · {len(material_text):,} символов")
    
    c1, c2 = st.columns(2)
    with c1:
        category = st.selectbox("Категория", st.session_state.data["categories"])
    with c2:
        title = st.text_input("Название", placeholder="Автоматически")
    
    if st.button("🚀 Сделать конспект + тест", type="primary", use_container_width=True):
        if not material_text.strip():
            st.warning("Добавь материал")
        else:
            with st.spinner("Делаю конспект и тест..."):
                summary = make_summary(material_text, st.session_state.length, "", "Без ИИ")
                quiz = make_quiz(material_text, "", "Без ИИ")
            
            note_id = hashlib.md5(f"{datetime.now()}{random.random()}".encode()).hexdigest()[:10]
            note = {
                "id": note_id,
                "title": title.strip() or f"Конспект {datetime.now().strftime('%d.%m.%Y %H:%M')}",
                "category": category,
                "summary": summary,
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
            
            st.success("Готово!")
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
            
            if st.button("Проверить и поделиться", key=f"chk_{note_id}", use_container_width=True):
                correct = sum(1 for i, q in enumerate(quiz) if answers.get(i) == q["correct"])
                total = len(quiz)
                percent = round(correct / total * 100) if total else 0
                grade, gclass = get_grade(percent)
                
                result = {
                    "date": datetime.now().isoformat(),
                    "title": note["title"],
                    "correct": correct,
                    "total": total,
                    "percent": percent,
                    "grade": grade,
                    "name": st.session_state.user_name or "Аноним"
                }
                st.session_state.data.setdefault("test_results", []).append(result)
                st.session_state.data.setdefault("shared_results", []).insert(0, result)
                # Оставляем только последние 30
                st.session_state.data["shared_results"] = st.session_state.data["shared_results"][:30]
                save_data(st.session_state.data)
                
                st.markdown(f"""
                <div class="card" style="text-align:center;">
                    <div style="font-size:2.3rem;font-weight:700;">{percent}%</div>
                    <div class="grade-box {gclass}">{grade}</div>
                    <div style="margin-top:0.5rem;opacity:0.8;">{correct} из {total}</div>
                </div>
                """, unsafe_allow_html=True)
                st.success("Результат добавлен в общую ленту!")

# ====================== 2. КОНСПЕКТЫ ======================
with tab2:
    st.markdown("#### Мои конспекты")
    if not st.session_state.data["notes"]:
        st.info("Пока пусто.")
    else:
        search = st.text_input("🔍 Поиск", placeholder="Поиск по конспектам...", label_visibility="collapsed")
        notes = st.session_state.data["notes"]
        if search.strip():
            q = search.lower()
            notes = [n for n in notes if q in n["title"].lower() or q in n.get("summary", "").lower()]
        
        for note in notes:
            with st.expander(f"📄 {note['title']} · {note['category']} · {note['created'][:10]}"):
                st.markdown(f"<span class='category-tag'>{note['category']}</span>", unsafe_allow_html=True)
                st.markdown(note["summary"])
                if st.button("🗑️ Удалить", key=f"d_{note['id']}"):
                    st.session_state.data["notes"] = [n for n in st.session_state.data["notes"] if n["id"] != note["id"]]
                    st.session_state.data["quizzes"] = [q for q in st.session_state.data["quizzes"] if q["id"] != note["id"]]
                    save_data(st.session_state.data)
                    st.rerun()

# ====================== 3. ТЕСТЫ ======================
with tab3:
    st.markdown("#### Все тесты")
    if not st.session_state.data["quizzes"]:
        st.info("Тестов пока нет.")
    else:
        for quiz in st.session_state.data["quizzes"]:
            with st.expander(f"🧪 {quiz['title']} · {len(quiz['questions'])} вопросов"):
                user_ans = {}
                for i, q in enumerate(quiz["questions"]):
                    st.markdown(f"**{i+1}. {q['question']}**")
                    ans = st.radio(" ", q["options"], key=f"t_{quiz['id']}_{i}", label_visibility="collapsed")
                    user_ans[i] = q["options"].index(ans) if ans in q["options"] else -1
                
                if st.button("Проверить", key=f"ct_{quiz['id']}", use_container_width=True):
                    correct = sum(1 for i, q in enumerate(quiz["questions"]) if user_ans.get(i) == q["correct"])
                    percent = round(correct / len(quiz["questions"]) * 100)
                    grade, gclass = get_grade(percent)
                    st.markdown(f'<div class="grade-box {gclass}">{percent}% · {grade}</div>', unsafe_allow_html=True)

# ====================== 4. ПОИСК ======================
with tab4:
    st.markdown("#### 🔍 Найти материалы")
    st.caption("Видеоуроки, объяснения и статьи — без ИИ")
    
    topic = st.text_input("Тема", placeholder="Например: Клеточная теория, Теорема Виета...")
    
    if topic.strip():
        q = quote_plus(topic.strip())
        st.markdown("##### Видео")
        st.markdown(f"""
        <a class="search-link" href="https://www.youtube.com/results?search_query={q}+урок" target="_blank">▶ YouTube — уроки</a>
        <a class="search-link" href="https://www.youtube.com/results?search_query={q}+объяснение" target="_blank">▶ YouTube — объяснение</a>
        <a class="search-link" href="https://www.youtube.com/results?search_query={q}+лекция" target="_blank">▶ YouTube — лекции</a>
        """, unsafe_allow_html=True)
        
        st.markdown("##### Статьи")
        st.markdown(f"""
        <a class="search-link" href="https://www.google.com/search?q={q}" target="_blank">🔍 Google</a>
        <a class="search-link" href="https://ru.wikipedia.org/w/index.php?search={q}" target="_blank">📖 Википедия</a>
        <a class="search-link" href="https://www.google.com/search?q={q}+конспект" target="_blank">📝 Готовые конспекты</a>
        """, unsafe_allow_html=True)

# ====================== 5. ЛЕНТА (делиться результатами) ======================
with tab5:
    st.markdown("#### 🤝 Лента результатов")
    st.caption("Здесь видно результаты тех, кто нажал «Поделиться». Можно поддерживать друг друга.")
    
    shared = st.session_state.data.get("shared_results", [])
    
    if not shared:
        st.info("Пока никто не поделился результатами. Пройди тест и нажми «Проверить и поделиться».")
    else:
        for r in shared[:20]:
            name = r.get("name") or "Аноним"
            st.markdown(f"""
            <div class="share-card">
                <div style="display:flex;justify-content:space-between;align-items:center;">
                    <div>
                        <strong>{name}</strong> · {r.get('title', '')[:40]}<br>
                        <small style="opacity:0.7;">{r.get('date','')[:16].replace('T',' ')}</small>
                    </div>
                    <div class="grade-box {get_grade(r.get('percent',0))[1]}">{r.get('percent',0)}%</div>
                </div>
            </div>
            """, unsafe_allow_html=True)

# ====================== 6. ЭКЗАМЕН ======================
with tab6:
    st.markdown("#### 📅 Месячный экзамен")
    today = date.today()
    current_month = today.strftime("%Y-%m")
    month_quizzes = [q for q in st.session_state.data["quizzes"] if q["created"].startswith(current_month)]
    
    st.info(f"Тестов за {today.strftime('%B')}: {len(month_quizzes)}")
    
    if month_quizzes:
        all_qs = []
        for qz in month_quizzes:
            for q in qz["questions"]:
                all_qs.append(q)
        
        num = st.slider("Вопросов", 5, min(15, len(all_qs)), min(8, len(all_qs)))
        
        if st.button("🎓 Начать", type="primary", use_container_width=True):
            st.session_state.exam_questions = random.sample(all_qs, min(num, len(all_qs)))
            st.session_state.exam_started = True
            st.rerun()
    
    if st.session_state.get("exam_started") and st.session_state.get("exam_questions"):
        st.markdown("### Экзамен")
        exam_ans = {}
        for i, q in enumerate(st.session_state.exam_questions):
            st.markdown(f"**{i+1}. {q['question']}**")
            ans = st.radio(" ", q["options"], key=f"e_{i}", label_visibility="collapsed")
            exam_ans[i] = q["options"].index(ans) if ans in q["options"] else -1
        
        if st.button("Сдать", type="primary", use_container_width=True):
            correct = sum(1 for i, q in enumerate(st.session_state.exam_questions) if exam_ans.get(i) == q["correct"])
            total = len(st.session_state.exam_questions)
            percent = round(correct / total * 100)
            grade, gclass = get_grade(percent)
            
            result = {
                "date": datetime.now().isoformat(),
                "title": "Месячный экзамен",
                "correct": correct,
                "total": total,
                "percent": percent,
                "grade": grade,
                "name": st.session_state.user_name or "Аноним"
            }
            st.session_state.data.setdefault("exam_results", []).append(result)
            st.session_state.data.setdefault("shared_results", []).insert(0, result)
            save_data(st.session_state.data)
            
            st.markdown(f"""
            <div class="card" style="text-align:center;">
                <div style="font-size:2.3rem;font-weight:700;">{percent}%</div>
                <div class="grade-box {gclass}">{grade}</div>
            </div>
            """, unsafe_allow_html=True)
            
            if st.button("Закрыть"):
                st.session_state.exam_started = False
                st.session_state.exam_questions = []
                st.rerun()

st.markdown("---")
st.caption("Полностью бесплатно · Без ключей · Зелёная тема")
