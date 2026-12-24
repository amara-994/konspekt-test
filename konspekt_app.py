import streamlit as st
import json
import os
import random
from datetime import datetime, date
from io import BytesIO
import hashlib

# ====================== НАСТРОЙКИ СТРАНИЦЫ ======================
st.set_page_config(
    page_title="Конспект + Тест",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="collapsed"  # лучше для телефона
)

# ====================== КАСТОМНЫЕ СТИЛИ (мобильный + темы) ======================
def apply_theme(theme: str):
    dark = theme == "Тёмная"
    
    bg = "#0e1117" if dark else "#f5f7fb"
    card_bg = "#1a1a2e" if dark else "#ffffff"
    border = "#2a2a4a" if dark else "#e2e8f0"
    text = "#f1f5f9" if dark else "#1e293b"
    muted = "#94a3b8" if dark else "#64748b"
    accent = "#60a5fa" if dark else "#2563eb"
    header_bg = "linear-gradient(135deg, #1e1b4b, #312e81)" if dark else "linear-gradient(135deg, #dbeafe, #bfdbfe)"
    tag_bg = "#1e3a5f" if dark else "#dbeafe"
    tag_text = "#93c5fd" if dark else "#1d4ed8"
    input_bg = "#1e293b" if dark else "#ffffff"
    
    st.markdown(f"""
    <style>
    /* ===== Базовые ===== */
    .stApp {{
        background-color: {bg};
        color: {text};
    }}
    
    /* ===== Шапка ===== */
    .main-header {{
        background: {header_bg};
        padding: 1rem 1.2rem;
        border-radius: 16px;
        margin-bottom: 1.2rem;
        border: 1px solid {border};
        box-shadow: 0 4px 12px rgba(0,0,0,0.08);
    }}
    .main-header h1 {{
        margin: 0;
        font-size: 1.55rem;
        font-weight: 700;
        color: {text};
    }}
    .main-header p {{
        margin: 0.25rem 0 0 0;
        font-size: 0.9rem;
        color: {muted};
    }}
    
    /* ===== Карточки ===== */
    .card {{
        background: {card_bg};
        border: 1px solid {border};
        border-radius: 14px;
        padding: 1.1rem;
        margin-bottom: 0.9rem;
    }}
    
    /* ===== Кнопки — большие для пальцев ===== */
    .stButton > button {{
        border-radius: 12px !important;
        font-weight: 600 !important;
        padding: 0.65rem 1.2rem !important;
        min-height: 48px !important;
        font-size: 1rem !important;
        transition: all 0.15s ease;
    }}
    .stButton > button[kind="primary"] {{
        background: {accent} !important;
        border: none !important;
    }}
    
    /* ===== Поля ввода ===== */
    .stTextArea textarea, .stTextInput input, .stSelectbox > div > div {{
        background-color: {input_bg} !important;
        color: {text} !important;
        border: 1px solid {border} !important;
        border-radius: 10px !important;
        font-size: 1rem !important;
    }}
    
    /* ===== Сайдбар ===== */
    div[data-testid="stSidebar"] {{
        background-color: {bg};
        border-right: 1px solid {border};
    }}
    div[data-testid="stSidebar"] .stMarkdown {{
        color: {text};
    }}
    
    /* ===== Теги категорий ===== */
    .category-tag {{
        display: inline-block;
        background: {tag_bg};
        color: {tag_text};
        padding: 0.25rem 0.7rem;
        border-radius: 20px;
        font-size: 0.8rem;
        font-weight: 500;
        margin-right: 0.35rem;
        margin-bottom: 0.25rem;
    }}
    
    /* ===== Вкладки — удобнее на телефоне ===== */
    button[data-baseweb="tab"] {{
        font-size: 0.95rem !important;
        padding: 0.7rem 0.9rem !important;
        font-weight: 600 !important;
    }}
    
    /* ===== Радио и слайдеры ===== */
    .stRadio > div {{
        gap: 0.6rem;
    }}
    
    /* ===== Мобильные улучшения ===== */
    @media (max-width: 768px) {{
        .main-header h1 {{
            font-size: 1.35rem !important;
        }}
        .main-header {{
            padding: 0.9rem 1rem !important;
            border-radius: 12px !important;
        }}
        .stButton > button {{
            width: 100% !important;
            min-height: 52px !important;
            font-size: 1.05rem !important;
        }}
        /* Делаем колонки вертикальными на телефоне */
        div[data-testid="column"] {{
            width: 100% !important;
            flex: 1 1 100% !important;
            min-width: 100% !important;
        }}
        /* Больше отступов */
        .block-container {{
            padding-top: 1rem !important;
            padding-left: 0.8rem !important;
            padding-right: 0.8rem !important;
        }}
        /* Вкладки компактнее */
        button[data-baseweb="tab"] {{
            font-size: 0.85rem !important;
            padding: 0.6rem 0.5rem !important;
        }}
    }}
    
    /* Убираем лишние отступы Streamlit */
    .block-container {{
        padding-top: 1.2rem;
        max-width: 1100px;
    }}
    
    /* Красивый expander */
    .streamlit-expanderHeader {{
        font-size: 1rem !important;
        font-weight: 600 !important;
    }}
    </style>
    """, unsafe_allow_html=True)

# ====================== ХРАНИЛИЩЕ ======================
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
        "exam_results": []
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
if "exam_mode" not in st.session_state:
    st.session_state.exam_mode = "Случайные вопросы"
if "exam_difficulty" not in st.session_state:
    st.session_state.exam_difficulty = "Смешанная"

# ====================== ИИ-ГЕНЕРАЦИЯ ======================
def generate_with_llm(prompt: str, api_key: str, max_tokens: int = 2500, temperature: float = 0.4) -> str:
    try:
        from openai import OpenAI
        client = OpenAI(
            api_key=api_key,
            base_url="https://api.x.ai/v1"  # Grok. Для OpenAI — удали эту строку
        )
        response = client.chat.completions.create(
            model="grok-3",
            messages=[
                {"role": "system", "content": "Ты опытный преподаватель и методист. Отвечай только на русском языке. Будь чётким, структурированным и полезным для подготовки к экзамену."},
                {"role": "user", "content": prompt}
            ],
            temperature=temperature,
            max_tokens=max_tokens
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        return f"Ошибка генерации: {str(e)}\n\nПроверь API-ключ и доступ к модели."

def make_summary(text: str, length: str, api_key: str) -> str:
    length_map = {
        "Короткий": "очень короткий (5–8 предложений, только самое главное, без воды)",
        "Средний": "средний (1–1.5 страницы, хорошо структурированный)",
        "Подробный": "подробный (2–3 страницы, с примерами, объяснениями и связями)"
    }
    prompt = f"""Сделай конспект материала в стиле ответа на экзаменационный билет.

Требования:
- Формат: как устный ответ студента на экзамене (уверенный, логичный)
- Длина: {length_map.get(length, "средний")}
- Структура: краткое введение → основные пункты с подпунктами → короткий вывод
- Язык: русский, академический, но понятный
- Ключевые термины выделяй жирным: **термин**
- Не пиши «В данном тексте говорится...» — сразу по делу

Материал:
{text[:14000]}
"""
    return generate_with_llm(prompt, api_key, max_tokens=3000)

def make_quiz(text: str, api_key: str, num_questions: int = 6) -> list:
    prompt = f"""На основе материала создай тест из {num_questions} вопросов для закрепления.

Формат ответа — СТРОГО JSON-массив (без markdown и пояснений):
[
  {{
    "question": "Текст вопроса",
    "options": ["Вариант A", "Вариант B", "Вариант C", "Вариант D"],
    "correct": 0,
    "explanation": "Краткое объяснение почему это правильный ответ"
  }}
]

Правила:
- correct — индекс правильного варианта (0–3)
- Вопросы разного типа: факты, понимание, применение, сравнение
- Варианты правдоподобные
- explanation — 1 предложение

Материал:
{text[:11000]}
"""
    raw = generate_with_llm(prompt, api_key, max_tokens=2200, temperature=0.35)
    try:
        raw = raw.replace("```json", "").replace("```", "").strip()
        start = raw.find("[")
        end = raw.rfind("]") + 1
        if start >= 0 and end > start:
            raw = raw[start:end]
        return json.loads(raw)
    except:
        return [{"question": "Не удалось сгенерировать тест. Попробуй ещё раз.", "options": ["Ок"], "correct": 0, "explanation": ""}]

def generate_exam_questions(notes_texts: list, num: int, difficulty: str, api_key: str) -> list:
    """Умная генерация вопросов для месячного экзамена на основе всех конспектов"""
    combined = "\n\n---\n\n".join(notes_texts[:8])  # ограничиваем объём
    
    diff_map = {
        "Лёгкая": "в основном на знание фактов и определений",
        "Средняя": "на понимание и умение объяснить",
        "Сложная": "на применение, сравнение, анализ и глубокое понимание",
        "Смешанная": "разной сложности: от простых фактов до анализа"
    }
    
    prompt = f"""Ты составляешь экзаменационный тест по накопленным материалам студента.

Сгенерируй {num} вопросов. Сложность: {diff_map.get(difficulty, "смешанная")}.

Формат — СТРОГО JSON-массив:
[
  {{
    "question": "Текст вопроса",
    "options": ["A", "B", "C", "D"],
    "correct": 0,
    "explanation": "Краткое объяснение"
  }}
]

Правила:
- Вопросы должны покрывать разные темы из материалов
- Не повторяй одни и те же формулировки
- Варианты ответов правдоподобные
- Только JSON, без лишнего текста

Материалы:
{combined[:16000]}
"""
    raw = generate_with_llm(prompt, api_key, max_tokens=2800, temperature=0.45)
    try:
        raw = raw.replace("```json", "").replace("```", "").strip()
        start = raw.find("[")
        end = raw.rfind("]") + 1
        if start >= 0 and end > start:
            raw = raw[start:end]
        return json.loads(raw)
    except:
        return []

# ====================== ЧТЕНИЕ ФАЙЛОВ ======================
def extract_text_from_file(uploaded) -> str:
    name = uploaded.name.lower()
    data = uploaded.read()
    try:
        if name.endswith(".txt"):
            return data.decode("utf-8", errors="ignore")
        elif name.endswith(".pdf"):
            from pypdf import PdfReader
            reader = PdfReader(BytesIO(data))
            pages = []
            for i, page in enumerate(reader.pages):
                text = page.extract_text() or ""
                if text.strip():
                    pages.append(text)
            return "\n\n".join(pages)
        elif name.endswith(".docx"):
            from docx import Document
            doc = Document(BytesIO(data))
            return "\n".join([p.text for p in doc.paragraphs if p.text.strip()])
        else:
            return ""
    except Exception as e:
        st.error(f"Ошибка чтения файла: {e}")
        return ""

# ====================== ИНТЕРФЕЙС ======================
apply_theme(st.session_state.theme)

# Шапка
st.markdown("""
<div class="main-header">
    <h1>📚 Конспект + Тест</h1>
    <p>Материал → конспект как ответ на билет → тест → месячный экзамен</p>
</div>
""", unsafe_allow_html=True)

# ----- САЙДБАР -----
with st.sidebar:
    st.markdown("### ⚙️ Настройки")
    
    theme = st.radio("Тема", ["Светлая", "Тёмная"],
                     index=0 if st.session_state.theme == "Светлая" else 1,
                     horizontal=True)
    if theme != st.session_state.theme:
        st.session_state.theme = theme
        st.rerun()
    
    st.session_state.length = st.select_slider(
        "Длина конспекта",
        options=["Короткий", "Средний", "Подробный"],
        value=st.session_state.length
    )
    
    st.divider()
    st.markdown("### 🔑 API-ключ")
    st.caption("Grok (xAI) или OpenAI")
    api_key = st.text_input("API Key", value=st.session_state.api_key, type="password",
                            placeholder="xai-... или sk-...")
    st.session_state.api_key = api_key
    
    st.divider()
    st.markdown("### 📁 Категории")
    new_cat = st.text_input("Новая категория", placeholder="Например: Химия")
    if st.button("➕ Добавить", use_container_width=True) and new_cat.strip():
        cat = new_cat.strip()
        if cat not in st.session_state.data["categories"]:
            st.session_state.data["categories"].append(cat)
            save_data(st.session_state.data)
            st.success(f"Добавлено: {cat}")
            st.rerun()
    
    for cat in st.session_state.data["categories"]:
        st.markdown(f"<span class='category-tag'>{cat}</span>", unsafe_allow_html=True)
    
    st.divider()
    st.caption(f"Конспектов: {len(st.session_state.data['notes'])} · Тестов: {len(st.session_state.data['quizzes'])}")

# ----- ВКЛАДКИ -----
tab1, tab2, tab3, tab4 = st.tabs(["📝 Новый", "📖 Конспекты", "🧪 Тесты", "📅 Экзамен"])

# ====================== ВКЛАДКА 1: НОВЫЙ МАТЕРИАЛ ======================
with tab1:
    st.markdown("#### Загрузи материал")
    
    input_method = st.radio("Способ", ["Текст", "PDF / DOCX / TXT"], horizontal=True, label_visibility="collapsed")
    
    material_text = ""
    
    if input_method == "Текст":
        material_text = st.text_area("Вставь текст", height=200,
                                     placeholder="Вставь сюда текст лекции, параграфа, статьи...")
    else:
        uploaded = st.file_uploader("Выбери файл", type=["pdf", "docx", "txt"],
                                    help="Поддерживаются PDF, Word и текстовые файлы")
        if uploaded:
            with st.spinner("Читаю файл..."):
                material_text = extract_text_from_file(uploaded)
            if material_text:
                st.success(f"Готово · {len(material_text):,} символов · {uploaded.name}")
                with st.expander("Предпросмотр текста"):
                    st.text(material_text[:2000] + ("..." if len(material_text) > 2000 else ""))
            else:
                st.warning("Не удалось извлечь текст. Попробуй другой файл.")
    
    col1, col2 = st.columns(2)
    with col1:
        category = st.selectbox("Категория", st.session_state.data["categories"])
    with col2:
        title = st.text_input("Название", placeholder="Автоматически, если пусто")
    
    if st.button("🚀 Сделать конспект + тест", type="primary", use_container_width=True):
        if not material_text.strip():
            st.warning("Добавь материал")
        elif not st.session_state.api_key:
            st.warning("Введи API-ключ в боковой панели (☰)")
        else:
            with st.spinner("Пишу конспект..."):
                summary = make_summary(material_text, st.session_state.length, st.session_state.api_key)
            
            with st.spinner("Составляю тест..."):
                quiz = make_quiz(material_text, st.session_state.api_key)
            
            note_id = hashlib.md5(f"{datetime.now()}{title}{random.random()}".encode()).hexdigest()[:10]
            note = {
                "id": note_id,
                "title": title.strip() or f"Конспект {datetime.now().strftime('%d.%m.%Y %H:%M')}",
                "category": category,
                "summary": summary,
                "source_preview": material_text[:500],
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
            st.markdown(f"<span class='category-tag'>{category}</span> · {st.session_state.length}", unsafe_allow_html=True)
            st.markdown(summary)
            
            st.markdown("### 🧪 Тест")
            answers = {}
            for i, q in enumerate(quiz):
                st.markdown(f"**{i+1}. {q['question']}**")
                ans = st.radio(f"q{i}", q["options"], key=f"new_{note_id}_{i}", label_visibility="collapsed")
                answers[i] = q["options"].index(ans) if ans in q["options"] else -1
            
            if st.button("Проверить", key=f"check_new_{note_id}", use_container_width=True):
                correct = 0
                for i, q in enumerate(quiz):
                    if answers.get(i) == q["correct"]:
                        correct += 1
                        st.success(f"✅ {i+1}. Верно")
                        if q.get("explanation"):
                            st.caption(q["explanation"])
                    else:
                        right = q["options"][q["correct"]]
                        st.error(f"❌ {i+1}. Правильно: **{right}**")
                        if q.get("explanation"):
                            st.caption(q["explanation"])
                st.info(f"**Результат: {correct} из {len(quiz)}**")

# ====================== ВКЛАДКА 2: КОНСПЕКТЫ + ПОИСК ======================
with tab2:
    st.markdown("#### Мои конспекты")
    
    if not st.session_state.data["notes"]:
        st.info("Пока пусто. Создай первый конспект во вкладке «Новый».")
    else:
        # Поиск + фильтр
        search_col, filter_col = st.columns([2, 1])
        with search_col:
            search_query = st.text_input("🔍 Поиск", placeholder="По названию или тексту конспекта...",
                                         label_visibility="collapsed")
        with filter_col:
            filter_cat = st.selectbox("Категория", ["Все"] + st.session_state.data["categories"],
                                      label_visibility="collapsed")
        
        notes = st.session_state.data["notes"]
        
        # Фильтрация
        if filter_cat != "Все":
            notes = [n for n in notes if n["category"] == filter_cat]
        
        if search_query.strip():
            q = search_query.lower().strip()
            notes = [n for n in notes if 
                     q in n["title"].lower() or 
                     q in n.get("summary", "").lower() or
                     q in n.get("source_preview", "").lower()]
        
        st.caption(f"Найдено: {len(notes)}")
        
        for note in notes:
            with st.expander(f"📄 {note['title']}  ·  {note['category']}  ·  {note['created'][:10]}"):
                st.markdown(f"<span class='category-tag'>{note['category']}</span> · {note.get('length', 'Средний')}", 
                            unsafe_allow_html=True)
                st.markdown(note["summary"])
                
                c1, c2 = st.columns(2)
                with c1:
                    if st.button("🗑️ Удалить", key=f"del_{note['id']}", use_container_width=True):
                        st.session_state.data["notes"] = [n for n in st.session_state.data["notes"] if n["id"] != note["id"]]
                        st.session_state.data["quizzes"] = [q for q in st.session_state.data["quizzes"] if q["id"] != note["id"]]
                        save_data(st.session_state.data)
                        st.rerun()
                with c2:
                    cats = st.session_state.data["categories"]
                    idx = cats.index(note["category"]) if note["category"] in cats else 0
                    new_c = st.selectbox("Категория", cats, index=idx, key=f"move_{note['id']}")
                    if new_c != note["category"]:
                        note["category"] = new_c
                        for qz in st.session_state.data["quizzes"]:
                            if qz["id"] == note["id"]:
                                qz["category"] = new_c
                        save_data(st.session_state.data)
                        st.rerun()

# ====================== ВКЛАДКА 3: ВСЕ ТЕСТЫ ======================
with tab3:
    st.markdown("#### Все тесты")
    
    if not st.session_state.data["quizzes"]:
        st.info("Тестов пока нет.")
    else:
        for quiz in st.session_state.data["quizzes"]:
            with st.expander(f"🧪 {quiz['title']} · {quiz['category']} · {len(quiz['questions'])} вопр."):
                user_ans = {}
                for i, q in enumerate(quiz["questions"]):
                    st.markdown(f"**{i+1}. {q['question']}**")
                    ans = st.radio(" ", q["options"], key=f"all_{quiz['id']}_{i}", label_visibility="collapsed")
                    user_ans[i] = q["options"].index(ans) if ans in q["options"] else -1
                
                if st.button("Проверить", key=f"chk_{quiz['id']}", use_container_width=True):
                    correct = sum(1 for i, q in enumerate(quiz["questions"]) if user_ans.get(i) == q["correct"])
                    st.success(f"Результат: **{correct} из {len(quiz['questions'])}**")
                    for i, q in enumerate(quiz["questions"]):
                        if user_ans.get(i) != q["correct"] and q.get("explanation"):
                            st.caption(f"{i+1}. {q['explanation']}")

# ====================== ВКЛАДКА 4: МЕСЯЧНЫЙ ЭКЗАМЕН (улучшенный) ======================
with tab4:
    st.markdown("#### 📅 Месячный экзамен")
    st.markdown("Нейросеть составляет новый экзамен на основе всех твоих конспектов за месяц.")
    
    today = date.today()
    current_month = today.strftime("%Y-%m")
    month_name = today.strftime("%B %Y")
    
    # Конспекты текущего месяца
    month_notes = [n for n in st.session_state.data["notes"] if n["created"].startswith(current_month)]
    month_quizzes = [q for q in st.session_state.data["quizzes"] if q["created"].startswith(current_month)]
    
    total_q = sum(len(q["questions"]) for q in month_quizzes)
    
    st.info(f"**{month_name}** · Конспектов: {len(month_notes)} · Вопросов в тестах: {total_q}")
    
    if len(month_notes) == 0:
        st.warning("За этот месяц пока нет конспектов. Создай несколько — и можно будет сдавать экзамен.")
    else:
        st.markdown("##### Настройки экзамена")
        
        c1, c2 = st.columns(2)
        with c1:
            exam_mode = st.selectbox(
                "Режим",
                ["Случайные из старых тестов", "Новые вопросы от нейросети"],
                help="«Новые вопросы» — нейросеть создаёт свежие вопросы по всем конспектам месяца"
            )
            st.session_state.exam_mode = exam_mode
        with c2:
            difficulty = st.selectbox(
                "Сложность",
                ["Лёгкая", "Средняя", "Сложная", "Смешанная"],
                index=3
            )
            st.session_state.exam_difficulty = difficulty
        
        max_q = 25 if exam_mode.startswith("Новые") else min(30, total_q) if total_q > 0 else 10
        num_exam = st.slider("Количество вопросов", 5, max_q, min(12, max_q))
        
        if st.button("🎓 Начать экзамен", type="primary", use_container_width=True):
            if not st.session_state.api_key and exam_mode.startswith("Новые"):
                st.error("Для генерации новых вопросов нужен API-ключ")
            else:
                with st.spinner("Готовлю экзамен..."):
                    if exam_mode.startswith("Новые"):
                        # Умная генерация новых вопросов
                        texts = [n["summary"] for n in month_notes]
                        exam_qs = generate_exam_questions(texts, num_exam, difficulty, st.session_state.api_key)
                        if not exam_qs:
                            st.error("Не удалось сгенерировать вопросы. Попробуй ещё раз или выбери другой режим.")
                            exam_qs = []
                    else:
                        # Случайные из существующих
                        all_qs = []
                        for qz in month_quizzes:
                            for q in qz["questions"]:
                                all_qs.append({**q, "from": qz["title"]})
                        exam_qs = random.sample(all_qs, min(num_exam, len(all_qs))) if all_qs else []
                
                if exam_qs:
                    st.session_state.exam_questions = exam_qs
                    st.session_state.exam_started = True
                    st.rerun()
    
    # Прохождение экзамена
    if st.session_state.get("exam_started") and st.session_state.get("exam_questions"):
        st.markdown("---")
        st.markdown("### Экзамен")
        st.caption(f"Режим: {st.session_state.exam_mode} · Сложность: {st.session_state.exam_difficulty}")
        
        exam_answers = {}
        for i, q in enumerate(st.session_state.exam_questions):
            st.markdown(f"**{i+1}. {q['question']}**")
            if q.get("from"):
                st.caption(f"Источник: {q['from']}")
            ans = st.radio("Варианты", q["options"], key=f"ex_{i}", label_visibility="collapsed")
            exam_answers[i] = q["options"].index(ans) if ans in q["options"] else -1
        
        if st.button("Сдать экзамен", type="primary", use_container_width=True):
            correct = sum(1 for i, q in enumerate(st.session_state.exam_questions) 
                          if exam_answers.get(i) == q["correct"])
            total = len(st.session_state.exam_questions)
            percent = round(correct / total * 100) if total else 0
            
            result = {
                "date": datetime.now().isoformat(),
                "correct": correct,
                "total": total,
                "percent": percent,
                "mode": st.session_state.exam_mode,
                "difficulty": st.session_state.exam_difficulty
            }
            st.session_state.data["exam_results"].append(result)
            save_data(st.session_state.data)
            
            st.balloons()
            st.success(f"**Результат: {correct} из {total} ({percent}%)**")
            
            # Разбор ошибок
            st.markdown("#### Разбор")
            for i, q in enumerate(st.session_state.exam_questions):
                is_ok = exam_answers.get(i) == q["correct"]
                if is_ok:
                    st.success(f"{i+1}. Верно")
                else:
                    right = q["options"][q["correct"]]
                    st.error(f"{i+1}. Правильный ответ: **{right}**")
                if q.get("explanation"):
                    st.caption(q["explanation"])
            
            if percent >= 85:
                st.markdown("### Отлично! 🏆")
            elif percent >= 70:
                st.markdown("### Хороший результат 💪")
            elif percent >= 50:
                st.markdown("### Есть что повторить 📖")
            else:
                st.markdown("### Нужно хорошенько повторить материал")
            
            if st.button("Закрыть экзамен", use_container_width=True):
                st.session_state.exam_started = False
                st.session_state.exam_questions = []
                st.rerun()
    
    # История
    if st.session_state.data["exam_results"]:
        st.markdown("---")
        st.markdown("#### История экзаменов")
        for r in reversed(st.session_state.data["exam_results"][-8:]):
            mode = r.get("mode", "")
            diff = r.get("difficulty", "")
            extra = f" · {mode}" if mode else ""
            st.markdown(f"- **{r['date'][:10]}** → {r['correct']}/{r['total']} ({r['percent']}%){extra}")

# Подвал
st.markdown("---")
st.caption("Совет: на телефоне нажми ☰ слева вверху, чтобы открыть настройки. Данные сохраняются автоматически.")
