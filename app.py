import streamlit as st
import matplotlib.pyplot as plt
from matplotlib_venn import venn2
from itertools import combinations, product

# Настройка страницы
st.set_page_config(
    page_title="Дискретна математика — Шуваєв Антон 24ПР2",
    page_icon="🧮",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS для красивого оформления
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        color: #00C853;
        text-align: center;
        margin-bottom: 2rem;
    }
    .task-section {
        background-color: #1e1e1e;
        padding: 2rem;
        border-radius: 10px;
        margin-bottom: 2rem;
    }
    .matrix-table {
        background-color: #2b2b2b;
        border-radius: 8px;
        padding: 1rem;
    }
    .green-cell {
        background-color: #00C853;
        color: white;
        font-weight: bold;
        text-align: center;
        padding: 8px;
        border-radius: 4px;
    }
    .gray-cell {
        background-color: #404040;
        color: #888888;
        text-align: center;
        padding: 8px;
        border-radius: 4px;
    }
</style>
""", unsafe_allow_html=True)

def parse_set(s):
    if not s.strip():
        return set()
    s = s.replace(";", ",")
    return set(x.strip() for x in s.split(",") if x.strip())

def calculate_task1(A_input, B_input, U_input):
    try:
        A = parse_set(A_input)
        B = parse_set(B_input)
        U = parse_set(U_input)
        
        # Вычисления
        union = A | B
        inter = A & B
        diff = A - B
        rev_diff = B - A
        sym_diff = A ^ B
        notA = U - A
        notB = U - B
        
        # Форматирование результатов
        fmt = lambda s: "{" + ", ".join(sorted(s)) + "}" if s else "{}"
        result_text = f"""A ∪ B  = {fmt(union)}
A ∩ B  = {fmt(inter)}
A \\ B  = {fmt(diff)}
B \\ A  = {fmt(rev_diff)}
A + B  = {fmt(sym_diff)}
¬A     = {fmt(notA)}
¬B     = {fmt(notB)}"""
        
        # Создание диаграмм Венна
        fig, axs = plt.subplots(2, 3, figsize=(12, 8))
        fig.patch.set_facecolor('#0e1117')
        axs = axs.flatten()
        
        operations = [
            ("A ∪ B", union, "#4CAF50"),
            ("A ∩ B", inter, "#2196F3"), 
            ("A \\ B", diff, "#FF9800"),
            ("B \\ A", rev_diff, "#9C27B0"),
            ("A + B", sym_diff, "#FF5252"),
            ("¬A", notA, "#00BCD4")
        ]
        
        for i, (name, operation, color) in enumerate(operations):
            if i < len(axs):
                onlyA = len(A - B)
                onlyB = len(B - A)
                both = len(A & B)
                
                v = venn2(subsets=(onlyA, onlyB, both), set_labels=("A", "B"), ax=axs[i])
                axs[i].set_facecolor('#0e1117')
                axs[i].set_title(name, color="white", fontsize=14)
                
                # Подсветка соответствующих областей
                if name == "A ∪ B":
                    ids = ["10", "01", "11"]
                elif name == "A ∩ B":
                    ids = ["11"]
                elif name == "A \\ B":
                    ids = ["10"]
                elif name == "B \\ A":
                    ids = ["01"]
                elif name == "A + B":
                    ids = ["10", "01"]
                elif name == "¬A":
                    ids = ["01"]
                else:
                    ids = []
                
                for id_ in ids:
                    p = v.get_patch_by_id(id_)
                    if p:
                        p.set_color(color)
                        p.set_alpha(0.6)
                
                for lbl in ["10", "01", "11"]:
                    if v.get_label_by_id(lbl):
                        v.get_label_by_id(lbl).set_text("")
        
        plt.tight_layout()
        
        # Сохранение результатов в session state
        st.session_state.task1_result = result_text
        st.session_state.task1_fig = fig
        
    except Exception as e:
        st.error(f"Помилка: {e}")

def normalize_input(s):
    return [x.strip() for x in s.split(",") if x.strip() != ""]

def power_set_ordered(s):
    subsets = []
    n = len(s)
    for r in range(n + 1):
        for comb in combinations(s, r):
            subsets.append(list(comb))
    subsets.sort(key=lambda t: (-len(t), tuple(str(x) for x in t)))
    return subsets

def cartesian_product(A, B):
    return list(product(A, B))

def calculate_task2(A_input, B_input):
    try:
        A = normalize_input(A_input)
        B = normalize_input(B_input)
        
        # Вычисления
        power_A = power_set_ordered(A)
        power_B = power_set_ordered(B)
        cart_AA = cartesian_product(A, A)
        cart_AB = cartesian_product(A, B)
        cart_BA = cartesian_product(B, A)
        cart_BB = cartesian_product(B, B)
        
        # Форматирование результатов
        result_text = f"Множина A: {A}\n"
        result_text += f"Множина B: {B}\n\n"
        
        result_text += "P(A) - потужність множини A:\n"
        for subset in power_A:
            result_text += f"  {subset}\n"
        
        result_text += "\nP(B) - потужність множини B:\n"
        for subset in power_B:
            result_text += f"  {subset}\n"
        
        result_text += f"\nA×A: {cart_AA}"
        result_text += f"\nA×B: {cart_AB}"
        result_text += f"\nB×A: {cart_BA}"
        result_text += f"\nB×B: {cart_BB}"
        
        st.session_state.task2_result = result_text
        
    except Exception as e:
        st.error(f"Помилка: {e}")

def parse_relation_input(s, X, Y):
    pairs = []
    errors = []
    if not s.strip():
        return pairs, ["Пустий ввід"]
    
    for raw in s.split(','):
        raw = raw.strip()
        if raw == "":
            continue
        parts = raw.split()
        if len(parts) != 2:
            errors.append(f"Некорректний формат пари: '{raw}'")
            continue
        a, b = parts[0].strip(), parts[1].strip()
        if a not in X:
            errors.append(f"Елемент '{a}' не в множині A")
            continue
        if b not in Y:
            errors.append(f"Елемент '{b}' не в множині B")
            continue
        pairs.append((a, b))
    
    seen = set()
    uniq = []
    for p in pairs:
        if p not in seen:
            uniq.append(p)
            seen.add(p)
    return uniq, errors

def make_matrix(X, Y, relation):
    rel_set = set(relation)
    return [[1 if (x, y) in rel_set else 0 for y in Y] for x in X]

def composition(R, S, A_order, C_order):
    b_to_c = {}
    for b, c in S:
        b_to_c.setdefault(b, []).append(c)
    
    comps = []
    seen = set()
    for a, b in R:
        for c in b_to_c.get(b, []):
            p = (a, c)
            if p not in seen:
                comps.append(p)
                seen.add(p)
    
    def keyfn(p):
        a, c = p
        return (A_order.index(a) if a in A_order else 9999,
                C_order.index(c) if c in C_order else 9999)
    comps.sort(key=keyfn)
    return comps

def calculate_task3(R_input, S_input, A_fixed, B_fixed, C_fixed):
    try:
        R, R_errs = parse_relation_input(R_input, A_fixed, B_fixed)
        S, S_errs = parse_relation_input(S_input, B_fixed, C_fixed)
        
        if R_errs or S_errs:
            error_text = ""
            if R_errs:
                error_text += "Помилки в R:\n" + "\n".join(f" - {e}" for e in R_errs) + "\n\n"
            if S_errs:
                error_text += "Помилки в S:\n" + "\n".join(f" - {e}" for e in S_errs)
            st.error(error_text)
            return
        
        # Вычисления
        R_matrix = make_matrix(A_fixed, B_fixed, R)
        S_matrix = make_matrix(B_fixed, C_fixed, S)
        RS = composition(R, S, A_fixed, C_fixed)
        RS_matrix = make_matrix(A_fixed, C_fixed, RS)
        
        # Текстовые результаты
        result_text = f"R = {R}\n"
        result_text += f"S = {S}\n\n"
        result_text += f"R∘S = {RS}\n\n"
        result_text += f"Область визначення R: {[a for a, _ in R]}\n"
        result_text += f"Область значень R: {[b for _, b in R]}\n"
        result_text += f"Обернене R: {[(b, a) for a, b in R]}"
        
        st.session_state.task3_text_result = result_text
        st.session_state.task3_matrices = {
            'R': R_matrix,
            'S': S_matrix, 
            'RS': RS_matrix
        }
        
    except Exception as e:
        st.error(f"Помилка: {e}")

def display_matrix(matrix, rows, cols):
    html = """
    <div class='matrix-table'>
    <table style='width: 100%; border-collapse: collapse;'>
        <tr>
            <th style='border: 1px solid #555; padding: 8px; background: #333;'></th>
    """
    
    # Заголовки столбцов
    for col in cols:
        html += f"<th style='border: 1px solid #555; padding: 8px; background: #333; text-align: center;'>{col}</th>"
    html += "</tr>"
    
    # Строки матрицы
    for i, row in enumerate(matrix):
        html += f"<tr><td style='border: 1px solid #555; padding: 8px; background: #333; font-weight: bold;'>{rows[i]}</td>"
        for val in row:
            if val == 1:
                html += "<td class='green-cell'>1</td>"
            else:
                html += "<td class='gray-cell'>0</td>"
        html += "</tr>"
    
    html += "</table></div>"
    st.markdown(html, unsafe_allow_html=True)

def show_main_page():
    st.markdown("""
    ## 🎯 Ласкаво просимо до програми з дискретної математики!
    
    Цей веб-додаток містить три основні завдання:
    
    ### 📊 Завдання 1: Операції над множинами
    - Об'єднання, перетин, різниця множин
    - Симетрична різниця
    - Доповнення множин
    - Візуалізація діаграмами Венна
    
    ### 🔢 Завдання 2: Потужність та декартові добутки
    - Потужність множин
    - Булеан (множина всіх підмножин)
    - Декартові добутки множин
    
    ### 🔄 Завдання 3: Відношення та композиції
    - Матриці відношень
    - Композиції відношень
    - Обернені відношення
    - Візуалізація матриць
    
    **📖 Використання:** Оберіть завдання в меню зліва та слідуйте інструкціям.
    """)

def show_task1():
    st.markdown('<div class="task-section">', unsafe_allow_html=True)
    st.header("📊 Завдання 1: Операції над множинами")
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.subheader("Введення даних")
        
        # Кнопка примера
        if st.button("📋 Завантажити приклад", key="example1"):
            example_A = "1, 2, 3, 4, 5"
            example_B = "3, 4, 5, 6, 7" 
            example_U = "1, 2, 3, 4, 5, 6, 7, 8, 9, 10"
        else:
            example_A = example_B = example_U = ""
        
        A_input = st.text_input("Множина A:", value=example_A, placeholder="Введіть елементи через кому: 1, 2, 3")
        B_input = st.text_input("Множина B:", value=example_B, placeholder="Введіть елементи через кому: 3, 4, 5")
        U_input = st.text_input("Універсум U:", value=example_U, placeholder="Введіть елементи через кому: 1, 2, 3, 4, 5, 6")
        
        if st.button("🔄 Обчислити", type="primary"):
            calculate_task1(A_input, B_input, U_input)
    
    with col2:
        st.subheader("Результати")
        if 'task1_result' in st.session_state:
            st.text_area("Результати операцій:", st.session_state.task1_result, height=200)
            
            # Показать диаграммы Венна
            if 'task1_fig' in st.session_state:
                st.pyplot(st.session_state.task1_fig)
    
    st.markdown('</div>', unsafe_allow_html=True)

def show_task2():
    st.markdown('<div class="task-section">', unsafe_allow_html=True)
    st.header("🔢 Завдання 2: Потужність та декартові добутки")
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.subheader("Введення даних")
        
        if st.button("📋 Завантажити приклад", key="example2"):
            example_A = "a, b, c"
            example_B = "1, 2"
        else:
            example_A = example_B = ""
        
        A_input = st.text_input("Множина A:", value=example_A, key="A2", placeholder="Введіть елементи через кому: a, b, c")
        B_input = st.text_input("Множина B:", value=example_B, key="B2", placeholder="Введіть елементи через кому: 1, 2, 3")
        
        if st.button("🔄 Обчислити", type="primary", key="calc2"):
            calculate_task2(A_input, B_input)
    
    with col2:
        st.subheader("Результати")
        if 'task2_result' in st.session_state:
            st.text_area("Результати:", st.session_state.task2_result, height=400)
    
    st.markdown('</div>', unsafe_allow_html=True)

def show_task3():
    st.markdown('<div class="task-section">', unsafe_allow_html=True)
    st.header("🔄 Завдання 3: Відношення та композиції")
    
    # Фиксированные множества
    A_fixed = ["2", "4", "8", "16", "32", "64"]
    B_fixed = ["1", "3", "9", "27", "81"] 
    C_fixed = ["1", "5", "25", "125", "625"]
    
    st.info(f"""
    **Фіксовані множини:**
    - A = {A_fixed}
    - B = {B_fixed} 
    - C = {C_fixed}
    """)
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.subheader("Введення відношень")
        
        if st.button("📋 Завантажити приклад", key="example3"):
            example_R = "2 3, 4 9, 8 27, 16 81"
            example_S = "3 5, 9 25, 27 125, 81 625"
        else:
            example_R = example_S = ""
        
        R_input = st.text_input("Відношення R (A → B):", value=example_R, 
                               placeholder="Формат: a b, a b, ... Наприклад: 2 3, 4 9")
        S_input = st.text_input("Відношення S (B → C):", value=example_S,
                               placeholder="Формат: b c, b c, ... Наприклад: 3 5, 9 25")
        
        if st.button("🔄 Обчислити", type="primary", key="calc3"):
            calculate_task3(R_input, S_input, A_fixed, B_fixed, C_fixed)
    
    with col2:
        st.subheader("Результати")
        if 'task3_text_result' in st.session_state:
            st.text_area("Результати:", st.session_state.task3_text_result, height=200)
    
    # Матрицы
    if 'task3_matrices' in st.session_state:
        st.subheader("📊 Матриці відношень")
        matrices = st.session_state.task3_matrices
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown("**Матриця R (A→B)**")
            display_matrix(matrices['R'], A_fixed, B_fixed)
        
        with col2:
            st.markdown("**Матриця S (B→C)**")
            display_matrix(matrices['S'], B_fixed, C_fixed)
            
        with col3:
            st.markdown("**Матриця R∘S (A→C)**")
            display_matrix(matrices['RS'], A_fixed, C_fixed)
    
    st.markdown('</div>', unsafe_allow_html=True)

def main():
    # Заголовок приложения
    st.markdown('<h1 class="main-header">Дискретна математика</h1>', unsafe_allow_html=True)
    st.markdown("**Роботу виконав: Шуваєв Антон, 24ПР2**")
    
    # Сайдбар для навигации
    st.sidebar.title("🧮 Навігація")
    task = st.sidebar.radio("Оберіть завдання:", [
        "Головна",
        "Завдання 1: Операції над множинами", 
        "Завдання 2: Потужність та декартові добутки",
        "Завдання 3: Відношення та композиції"
    ])
    
    if task == "Головна":
        show_main_page()
    elif task == "Завдання 1: Операції над множинами":
        show_task1()
    elif task == "Завдання 2: Потужність та декартові добутки":
        show_task2()
    elif task == "Завдання 3: Відношення та композиції":
        show_task3()

if __name__ == "__main__":
    main()
