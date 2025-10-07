import streamlit as st
import random

# ----------------------------------------------------
# 1. ESTILO Y CONFIGURACIÓN INICIAL
# ----------------------------------------------------
st.set_page_config(
    page_title="Quiz de Cultura General",
    layout="centered",
    initial_sidebar_state="expanded"
)

# Estilo para mejorar la presentación de los mensajes de resultado
st.markdown("""
<style>
/* Centrar el contenido de los mensajes */
div.stSuccess > div {
    font-size: 1.1em;
    font-weight: bold;
}
div.stError > div {
    font-size: 1.1em;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)


# ----------------------------------------------------
# 2. DATOS DEL QUIZ
# ----------------------------------------------------

QUIZ_QUESTIONS = [
    {
        "question": "¿Cuál es el río más largo del mundo?",
        "options": ["Amazonas", "Nilo", "Yangtsé", "Misisipi"],
        "correct_answer": "Amazonas",
        "category": "Geografía"
    },
    {
        "question": "¿En qué año llegó el hombre a la Luna?",
        "options": ["1965", "1969", "1971", "1975"],
        "correct_answer": "1969",
        "category": "Historia"
    },
    {
        "question": "¿Cuál es el país con más habitantes del mundo?",
        "options": ["India", "China", "Estados Unidos", "Indonesia"],
        "correct_answer": "India",
        "category": "Geografía"
    },
    {
        "question": "¿Qué elemento químico tiene como símbolo 'Fe'?",
        "options": ["Fósforo", "Flúor", "Hierro", "Helio"],
        "correct_answer": "Hierro",
        "category": "Ciencia"
    },
    {
        "question": "¿Quién escribió 'Cien años de soledad'?",
        "options": ["Mario Vargas Llosa", "Gabriel García Márquez", "Julio Cortázar", "Pablo Neruda"],
        "correct_answer": "Gabriel García Márquez",
        "category": "Literatura"
    },
    {
        "question": "¿Cuál es la capital de Australia?",
        "options": ["Sídney", "Melbourne", "Canberra", "Perth"],
        "correct_answer": "Canberra",
        "category": "Geografía"
    },
    {
        "question": "¿Cuál es la unidad básica de la vida?",
        "options": ["Molécula", "Átomo", "Célula", "Tejido"],
        "correct_answer": "Célula",
        "category": "Biología"
    },
    {
        "question": "¿Qué número es el factorial de 4 (4!)?",
        "options": ["16", "24", "12", "8"],
        "correct_answer": "24",
        "category": "Matemáticas"
    }
]

# ----------------------------------------------------
# 3. FUNCIONES DE CONTROL DEL QUIZ
# ----------------------------------------------------

def initialize_session():
    """Configura el estado inicial de la sesión si es la primera vez."""
    if 'current_question_index' not in st.session_state:
        st.session_state.current_question_index = 0
        st.session_state.score = 0
        st.session_state.quiz_started = False
        st.session_state.quiz_finished = False
        st.session_state.questions = random.sample(QUIZ_QUESTIONS, len(QUIZ_QUESTIONS))
        st.session_state.last_message = ""

def start_quiz():
    """Reinicia o inicia el quiz."""
    st.session_state.current_question_index = 0
    st.session_state.score = 0
    st.session_state.quiz_started = True
    st.session_state.quiz_finished = False
    st.session_state.questions = random.sample(QUIZ_QUESTIONS, len(QUIZ_QUESTIONS))
    st.session_state.last_message = "¡Mucha suerte! El quiz ha comenzado."

def next_question():
    """Procesa la respuesta actual y avanza a la siguiente pregunta."""
    
    question_index = st.session_state.current_question_index
    question_data = st.session_state.questions[question_index]
    
    # Intenta obtener la opción seleccionada del widget de radio
    selected_option = st.session_state.get(f"q_{question_index}") 
    
    if selected_option is None:
        st.session_state.last_message = "🔴 ¡Por favor, selecciona una opción antes de avanzar!"
        return

    # 1. Evaluar y actualizar la puntuación
    if selected_option == question_data["correct_answer"]:
        st.session_state.score += 1
        st.session_state.last_message = "🟢 ¡Respuesta Correcta! +1 Punto."
    else:
        st.session_state.last_message = f"🟠 Respuesta Incorrecta. La correcta era: **{question_data['correct_answer']}**"

    # 2. Avanzar al siguiente índice
    st.session_state.current_question_index += 1
    
    # NOTA: st.rerun() no es necesario porque el callback de botón ya fuerza la re-ejecución


def show_question(index, question_data):
    """Muestra la pregunta y el formulario."""
    
    st.subheader(f"Pregunta {index + 1} de {len(st.session_state.questions)}")
    st.markdown(f"**Categoría:** {question_data['category']}")
    st.title(question_data["question"])
    
    # Mostrar opciones como botones de radio
    st.radio(
        "Selecciona tu respuesta:",
        question_data["options"],
        key=f"q_{index}",
        index=None, 
    )
    
    # Botón que llama a next_question()
    st.button("Siguiente Pregunta", on_click=next_question, use_container_width=True)


def show_results():
    """Muestra la puntuación final."""
    st.session_state.quiz_finished = True
    
    total_questions = len(st.session_state.questions)
    score = st.session_state.score
    percentage = (score / total_questions) * 100
    
    st.title("🎉 ¡Quiz Terminado! 🎉")
    st.markdown(f"## Tu puntuación final es: **{score} / {total_questions}**")
    
    # Mensaje basado en el rendimiento
    if percentage >= 80:
        st.balloons()
        st.success("¡Felicidades! Tienes un conocimiento sobresaliente.")
    elif percentage >= 50:
        st.info("¡Buen trabajo! Tienes una base sólida de cultura general.")
    else:
        st.warning("Puedes mejorar. ¡Sigue practicando!")
        
    # Botón de reinicio
    st.button("Reiniciar Quiz", on_click=start_quiz, use_container_width=True)


# ----------------------------------------------------
# 4. LÓGICA PRINCIPAL DE LA APLICACIÓN
# ----------------------------------------------------

# Inicializar el estado de la sesión
initialize_session()

# Sidebar para información de la sesión
st.sidebar.header("Progreso del Quiz")
st.sidebar.metric(label="Total de Preguntas", value=f"{len(QUIZ_QUESTIONS)}")
st.sidebar.metric(label="Puntuación Actual", value=f"{st.session_state.score}")

# Mostrar mensajes de retroalimentación de la respuesta anterior
if st.session_state.last_message:
    st.markdown(f'<div style="background-color: #333333; padding: 10px; border-radius: 5px; margin-bottom: 20px;">{st.session_state.last_message}</div>', unsafe_allow_html=True)
    # Limpiar el mensaje para que no se muestre en la siguiente pregunta (solo después de la acción)
    if st.session_state.last_message.startswith(("🟢", "🟠")):
        st.session_state.last_message = "" 


if not st.session_state.quiz_started:
    # Pantalla de inicio
    st.title("🧠 Quiz de Cultura General 🌍")
    st.markdown("Pon a prueba tus conocimientos en múltiples categorías.")
    st.markdown(f"**Hay {len(QUIZ_QUESTIONS)} preguntas en total.**")
    st.button("Comenzar Quiz", on_click=start_quiz, use_container_width=True, type="primary")

elif st.session_state.current_question_index < len(st.session_state.questions):
    # Mostrar la pregunta actual
    current_index = st.session_state.current_question_index
    current_q_data = st.session_state.questions[current_index]
    show_question(current_index, current_q_data)

else:
    # Mostrar resultados
    show_results()