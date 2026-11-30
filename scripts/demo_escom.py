"""
Memoria de demostración: el día a día de un estudiante de Ingeniería en Inteligencia Artificial
en la ESCOM del IPN, a finales del semestre (noviembre de 2026).

    python scripts/demo_escom.py

Necesita el stack local en marcha (`python scripts/dev_stack.py`). Carga notas, decisiones con su
razonamiento, versiones de un mismo objetivo, relaciones, contradicciones, un episodio de
razonamiento del agente y dos rutinas, para que cada vista del Dashboard tenga algo que mostrar.
La guía para presentarlo está en docs/demo/guia-demo.md.

Personas, profesores y cifras son ficticios; los nombres de la escuela, materias y lugares del
IPN son reales para que el ejemplo se sienta cercano.
"""
import sys
import uuid

import httpx

MEMORY_URL = "http://localhost:8001"
AGENTS_URL = "http://localhost:8002"
AUTHOR = "damian"

# --------------------------------------------------------------------------------------------
# Notas. Cada una: clave interna, tipo, título, contenido y, opcionalmente, importancia,
# confianza, estado, origen (provenance) y metadatos.
# --------------------------------------------------------------------------------------------
NODES = [
    # --- Proyectos ---------------------------------------------------------------------------
    {"key": "tt", "type": "project", "importance": 0.95,
         "title": "Trabajo Terminal: detección de baches con visión por computadora",
         "content": "Mi TT (Trabajo Terminal) en la ESCOM, en equipo con Andrea y Luis. Detectar y "
                 "clasificar baches en video de cámara de tablero para reportarlos al "
                 "ayuntamiento. Directora: Dra. Elena Ríos. Este semestre presentamos TT1 "
                 "(protocolo, estado del arte y prototipo); TT2 es el siguiente semestre.",
         "source": {"kind": "cli", "uri": "mindos://captura/tt"}},
    {"key": "pln", "type": "project", "importance": 0.8,
         "title": "Proyecto final de PLN: clasificador de quejas del Metro",
         "content": "Proyecto final de Procesamiento de Lenguaje Natural. Clasificar tuits y quejas "
                 "dirigidas al Metro de la CDMX en categorías (retraso, seguridad, limpieza, "
                 "accesibilidad). Equipo con Sofía. Entrega y exposición el 10 de diciembre.",
         "source": {"kind": "cli", "uri": "mindos://captura/pln"}},
    {"key": "servicio", "type": "project", "importance": 0.55,
         "title": "Servicio social en el laboratorio de visión del CIC",
         "content": "Trámite del servicio social en un laboratorio de visión del CIC (Centro de "
                 "Investigación en Computación), a diez minutos caminando de la ESCOM. "
                 "Empezaría en febrero; me sirve para el TT y para conocer la maestría."},

    # --- Personas ---------------------------------------------------------------------------
    {"key": "rios", "type": "person", "importance": 0.8,
         "title": "Dra. Elena Ríos — directora de TT",
         "content": "Directora de mi Trabajo Terminal. Profesora de Visión Artificial. Asesorías los "
                 "martes 13:00 en el edificio de gobierno, tercer piso. Prefiere que le mande "
                 "avances por correo el lunes y que lleguemos con preguntas concretas."},
    {"key": "andrea", "type": "person", "importance": 0.6,
         "title": "Andrea — equipo de TT",
         "content": "Compañera de TT. Lleva el etiquetado y la recolección de video. Muy buena en "
                 "anotación con CVAT; vive por Indios Verdes y puede grabar la ruta del 101."},
    {"key": "luis", "type": "person", "importance": 0.6,
         "title": "Luis — equipo de TT",
         "content": "Compañero de TT. Se encarga de la app móvil y del backend del reporte. Trabaja "
                 "medio tiempo, así que solo puede reunirse en las tardes."},

    # --- Materias y horario -----------------------------------------------------------------
    {"key": "horario", "type": "note", "importance": 0.6,
         "title": "Horario del semestre 2027/1",
         "content": "Lunes y miércoles: Redes Neuronales y Aprendizaje Profundo 7:00, Procesamiento "
                 "de Lenguaje Natural 10:30. Martes y jueves: Visión Artificial 8:30, Ética y "
                 "Legislación Informática 12:00. Viernes: Algoritmos Bioinspirados 7:00 y "
                 "asesoría de TT. Inglés en el CENLEX los sábados.",
         "source": {"kind": "image", "uri": "captura://horario-saes.png",
                     "metadata": {"descripcion": "Captura del horario en el SAES"}}},
    {"key": "rnap", "type": "note", "importance": 0.6,
         "title": "Redes Neuronales: lo que entra en el segundo parcial",
         "content": "Retropropagación con regularización L2 y dropout, redes convolucionales "
                 "(convolución, padding, stride, pooling), batch normalization y una pregunta de "
                 "transformers (atención escalada por producto punto). Examen el 4 de diciembre.",
         "source": {"kind": "audio", "uri": "nota-de-voz://2026-11-23-rnap",
                     "metadata": {"duracion_s": 74}}},
    {"key": "bioinsp", "type": "note", "importance": 0.45,
         "title": "Algoritmos Bioinspirados: práctica de PSO",
         "content": "Práctica 5: optimización por enjambre de partículas (PSO) sobre la función de "
                 "Rastrigin. Con 30 partículas, inercia 0.7 y c1=c2=1.5 converge en ~200 "
                 "iteraciones. Comparar contra el algoritmo genético de la práctica 3."},
    {"key": "etica", "type": "note", "importance": 0.4,
         "title": "Ética: ensayo sobre reconocimiento facial en espacios públicos",
         "content": "Ensayo de 3 cuartillas sobre el uso de reconocimiento facial en el transporte "
                 "público. Postura: no sin evaluación de impacto y sin auditoría externa. Citar la "
                 "Ley Federal de Protección de Datos Personales en Posesión de los Particulares."},

    # --- Tareas -----------------------------------------------------------------------------
    {"key": "t_tt1", "type": "task", "importance": 0.95,
         "title": "Entregar documento de TT1 a la CATT",
         "content": "Subir el reporte técnico de TT1 firmado por la directora y preparar la "
                 "presentación de 15 minutos ante los sinodales. Falta: capítulo de resultados "
                 "preliminares y la firma de la Dra. Ríos."},
    {"key": "t_pln", "type": "task", "importance": 0.8,
         "title": "Terminar el notebook del clasificador de quejas",
         "content": "Afinar BETO con las 3,200 quejas etiquetadas, reportar F1 macro por clase y "
                 "matriz de confusión. Preparar 10 diapositivas para el 10 de diciembre."},
    {"key": "t_beca", "type": "task", "importance": 0.7,
         "title": "Renovar la beca institucional",
         "content": "Para renovar la beca: subir comprobante de inscripción y la constancia de calificaciones del SAES "
                 "antes del cierre de la convocatoria. Promedio actual 8.9; el mínimo es 8.0."},
    {"key": "t_servicio", "type": "task", "importance": 0.5,
         "title": "Pedir carta de aceptación del servicio social",
         "content": "Escribirle al responsable del laboratorio del CIC para la carta de aceptación "
                 "y registrar el programa en el sistema de servicio social antes de enero."},

    # --- Recursos y conceptos ---------------------------------------------------------------
    {"key": "rdd", "type": "resource", "importance": 0.75,
         "title": "Dataset RDD2022 (Road Damage Detection)",
         "content": "Dataset público con ~47 mil imágenes de daños en pavimento de seis países, "
                 "etiquetado en clases de grietas longitudinales, transversales, de cocodrilo y "
                 "baches. Sirve para preentrenar antes de afinar con video de la CDMX.",
         "source": {"kind": "web", "uri": "https://github.com/sekilab/RoadDamageDetector"}},
    {"key": "yolo", "type": "technology", "importance": 0.7,
         "title": "YOLOv8",
         "content": "Detector de una etapa de Ultralytics. Corre en tiempo real en una GPU modesta y "
                 "exporta a TFLite para el celular. Variantes n, s, m, l, x según tamaño."},
    {"key": "beto", "type": "technology", "importance": 0.6,
         "title": "BETO (BERT en español)",
         "content": "Modelo BERT preentrenado con corpus en español de la Universidad de Chile. "
                 "Mejor punto de partida que mBERT para texto coloquial mexicano."},
    {"key": "atencion", "type": "concept", "importance": 0.5,
         "title": "Atención escalada por producto punto",
         "content": "softmax(QKᵀ / √d_k)·V. Se divide entre √d_k para que el producto punto no crezca "
                 "con la dimensión y el softmax no se sature. Pregunta segura del segundo parcial."},
    {"key": "map", "type": "concept", "importance": 0.45,
         "title": "mAP@0.5 en detección de objetos",
         "content": "Precisión media promediada entre clases, contando como acierto una caja con "
                 "IoU ≥ 0.5 contra la etiqueta. Es la métrica que reportaremos en el TT."},

    # --- Investigación del TT ---------------------------------------------------------------
    {"key": "q_modelo", "type": "question", "importance": 0.8,
         "title": "¿Qué detector usar para baches en tiempo real en el celular?",
         "content": "Necesitamos ≥ 15 FPS en un celular de gama media y mAP@0.5 decente con lluvia "
                 "y de noche. Candidatos: YOLOv8, RT-DETR y Faster R-CNN."},
    {"key": "ev_yolo", "type": "evidence", "importance": 0.7,
         "title": "Prueba: YOLOv8s en el video de Calzada Ticomán",
         "content": "YOLOv8s preentrenado en RDD2022 y afinado con 600 cuadros nuestros: mAP@0.5 de "
                 "0.61 en validación y 23 FPS exportado a TFLite en un Moto G84.",
         "source": {"kind": "cli", "uri": "experimento://tt/yolov8s-run-07"}},
    {"key": "ev_frcnn", "type": "evidence", "importance": 0.6,
         "title": "Prueba: Faster R-CNN con el mismo conjunto",
         "content": "Faster R-CNN ResNet-50: mAP@0.5 de 0.64, apenas 3 puntos arriba, pero a 4 FPS "
                 "en el mismo celular. No cumple el requisito de tiempo real.",
         "source": {"kind": "cli", "uri": "experimento://tt/frcnn-run-02"}},
    {"key": "h_lluvia", "type": "hypothesis", "importance": 0.7, "status": "hypothesis", "confidence": 0.4,
         "title": "Hipótesis: lluvia sintética sube el mAP de noche",
         "content": "Si aumentamos los datos con lluvia y reflejos sintéticos (albumentations), el "
                 "mAP en video nocturno debería subir al menos 5 puntos. Falta medirlo."},
    {"key": "obs_noche", "type": "observation", "importance": 0.6,
         "title": "Los falsos positivos de noche son charcos",
         "content": "Revisando 200 detecciones nocturnas, el 70 % de los falsos positivos eran "
                 "charcos con reflejo de faros. Por eso la hipótesis de la lluvia sintética.",
         "source": {"kind": "whatsapp", "uri": "whatsapp://grupo/tt-baches",
                     "metadata": {"remitente": "Andrea"}}},

    # --- Hechos y avisos (incluyen dos contradicciones) -------------------------------------
    {"key": "f_fecha_mia", "type": "fact", "importance": 0.8, "status": "fact", "confidence": 0.6,
         "title": "La evaluación de TT1 es el 12 de diciembre",
         "content": "Anoté que la presentación de TT1 ante sinodales es el viernes 12 de diciembre.",
         "source": {"kind": "whatsapp", "uri": "whatsapp://grupo/generacion-iia",
                     "metadata": {"remitente": "grupo de la generación"}}},
    {"key": "f_fecha_catt", "type": "fact", "importance": 0.9, "status": "fact", "confidence": 0.95,
         "title": "Aviso de la CATT: evaluaciones de TT1 del 8 al 10 de diciembre",
         "content": "Correo oficial de la CATT: las presentaciones de TT1 son del 8 al 10 de "
                 "diciembre; el calendario por equipo se publica el 3 de diciembre.",
         "source": {"kind": "pdf", "uri": "correo://catt/calendario-tt1.pdf"}},
    {"key": "f_dataset_protocolo", "type": "fact", "importance": 0.7, "status": "fact", "confidence": 0.9,
         "title": "El protocolo dice que el dataset será 100 % propio",
         "content": "En el protocolo registrado escribimos que todo el entrenamiento sería con video "
                 "recolectado por el equipo en la CDMX.",
         "source": {"kind": "pdf", "uri": "drive://tt/protocolo-registrado.pdf"}},

    # --- Aprendizajes, ideas, experiencias --------------------------------------------------
    {"key": "l_semillas", "type": "learning", "importance": 0.7,
         "title": "Aprendizaje: fijar semillas y guardar la configuración de cada corrida",
         "content": "Perdí una tarde porque no pude reproducir el mAP de 0.61: no había fijado la "
                 "semilla ni guardado los hiperparámetros. Ahora cada corrida guarda su YAML y el "
                 "commit del código."},
    {"key": "l_asesoria", "type": "learning", "importance": 0.6,
         "title": "Aprendizaje: llegar a asesoría con una pregunta y una gráfica",
         "content": "Las asesorías rinden el doble si llevo una pregunta concreta y una gráfica de "
                 "resultados. La Dra. Ríos responde rápido cuando ve números."},
    {"key": "l_colab", "type": "learning", "importance": 0.5,
         "title": "Aprendizaje: Colab gratis se corta a mitad del entrenamiento",
         "content": "Dos veces se desconectó la sesión a las 3 horas. Guardar checkpoints cada época "
                 "en Drive o usar la GPU del laboratorio."},
    {"key": "i_app", "type": "idea", "importance": 0.5,
         "title": "Idea: mapa público de baches por alcaldía",
         "content": "Si el TT funciona, publicar un mapa con los baches detectados por alcaldía y "
                 "cuántos días llevan sin repararse. Podría servir como proyecto para un hackathon."},
    {"key": "i_tutor", "type": "idea", "importance": 0.4,
         "title": "Idea: tutor de estudio con mis propios apuntes",
         "content": "Usar MindOS para que me haga preguntas tipo examen a partir de mis notas de "
                 "Redes Neuronales antes de cada parcial."},
    {"key": "e_hack", "type": "event", "importance": 0.5,
         "title": "Hackathon del IPN — segundo lugar",
         "content": "Segundo lugar con una app de rutas accesibles en el Metro. Aprendí que una demo "
                 "que funciona vale más que diez diapositivas."},
    {"key": "x_transporte", "type": "experience", "importance": 0.3,
         "title": "Trayecto: Metro Politécnico, 1 h 10 min desde casa",
         "content": "Salgo a las 5:40 para la clase de 7:00. Aprovecho el trayecto para repasar "
                 "tarjetas de estudio; los lunes la línea 5 va más llena."},
    {"key": "x_cafe", "type": "note", "importance": 0.2,
         "title": "Dónde estudiar en la ESCOM",
         "content": "La biblioteca cierra a las 20:00; los cubículos del segundo piso tienen "
                 "enchufes. Los viernes en la tarde hay lugar en el laboratorio de IA."},
    {"key": "q_maestria", "type": "question", "importance": 0.6,
         "title": "¿Maestría en el CIC al terminar o trabajar primero?",
         "content": "Pros de la maestría: beca de posgrado y seguir en visión por computadora. "
                 "Pros de trabajar: experiencia y ahorro. Decidir antes de abril, cuando abre la "
                 "convocatoria."},
]

# --------------------------------------------------------------------------------------------
# Versiones: el objetivo del TT cambió tras las asesorías; así la historia y el «as-of» de la
# línea de tiempo muestran cómo evolucionó una idea.
# --------------------------------------------------------------------------------------------
TT_OBJECTIVE_VERSIONS = [
    "Objetivo del Trabajo Terminal, v1 (agosto): desarrollar una app que detecte baches con la cámara del celular.",
    "Objetivo del Trabajo Terminal, v2 (septiembre): detectar y clasificar baches en video de cámara de tablero con un "
    "modelo entrenado solo con video propio de la CDMX, y generar reportes georreferenciados.",
    "Objetivo del Trabajo Terminal, v3 (noviembre, tras asesoría): detectar y clasificar baches en tiempo real (≥ 15 FPS "
    "en un celular de gama media) preentrenando en RDD2022 y afinando con video propio de la "
    "CDMX; generar reportes georreferenciados por alcaldía.",
]

# --------------------------------------------------------------------------------------------
# Decisiones con su razonamiento, la evidencia que las sostiene y lo que afectan.
# --------------------------------------------------------------------------------------------
DECISIONS = [
    {"key": "d_yolo", "importance": 0.9, "confidence": 0.8,
         "title": "Decisión: YOLOv8s como detector del TT",
         "content": "Usaremos YOLOv8s exportado a TFLite como detector principal del prototipo.",
         "rationale": "Faster R-CNN gana 3 puntos de mAP pero corre a 4 FPS; YOLOv8s da 23 FPS y "
                   "cumple el requisito de tiempo real. La diferencia de precisión se puede "
                   "recuperar con más datos nocturnos.",
         "evidence": ["ev_yolo", "ev_frcnn", "yolo"], "affects": ["tt"]},
    {"key": "d_rdd", "importance": 0.8, "confidence": 0.75,
         "title": "Decisión: preentrenar con RDD2022 y afinar con video propio",
         "content": "Preentrenamos con RDD2022 y afinamos con nuestros 600 cuadros etiquetados.",
         "rationale": "Con solo video propio el modelo no pasaba de 0.38 de mAP. La Dra. Ríos lo "
                   "aprobó en la asesoría del 18 de noviembre; hay que actualizar el protocolo.",
         "evidence": ["rdd"], "affects": ["tt"]},
    {"key": "d_beto", "importance": 0.7, "confidence": 0.7,
         "title": "Decisión: BETO en lugar de mBERT para las quejas del Metro",
         "content": "El clasificador de quejas parte de BETO afinado, no de mBERT.",
         "rationale": "En una prueba rápida BETO dio 0.81 de F1 macro contra 0.74 de mBERT con el "
                   "mismo número de épocas; el texto es coloquial y muy mexicano.",
         "evidence": ["beto"], "affects": ["pln"]},
    {"key": "d_gpu", "importance": 0.6, "confidence": 0.7,
         "title": "Decisión: entrenar en la GPU del laboratorio los viernes",
         "content": "Los entrenamientos largos se hacen en la GPU del laboratorio de IA los viernes "
                 "en la tarde; Colab queda para pruebas cortas.",
         "rationale": "Colab gratis se desconectó dos veces a las 3 horas y Colab Pro cuesta lo que "
                   "una semana de pasajes y comidas.",
         "evidence": ["l_colab"], "affects": ["tt"]},
]

# --------------------------------------------------------------------------------------------
# Relaciones extra entre notas.
# --------------------------------------------------------------------------------------------
RELATIONS = [
    ("andrea", "tt", "PART_OF"), ("luis", "tt", "PART_OF"), ("rios", "tt", "RELATED_TO"),
    ("t_tt1", "tt", "PART_OF"), ("t_pln", "pln", "PART_OF"), ("t_servicio", "servicio", "PART_OF"),
    ("q_modelo", "tt", "PART_OF"), ("ev_yolo", "q_modelo", "ANSWERS"),
    ("ev_frcnn", "q_modelo", "ANSWERS"), ("obs_noche", "h_lluvia", "SUPPORTS"),
    ("h_lluvia", "tt", "RELATED_TO"), ("map", "ev_yolo", "RELATED_TO"),
    ("l_semillas", "ev_yolo", "DERIVED_FROM"), ("l_asesoria", "rios", "RELATED_TO"),
    ("atencion", "rnap", "PART_OF"), ("beto", "pln", "RELATED_TO"), ("i_app", "tt", "DERIVED_FROM"),
    ("i_app", "e_hack", "RELATED_TO"), ("servicio", "q_maestria", "RELATED_TO"),
    ("f_fecha_catt", "t_tt1", "RELATED_TO"), ("i_tutor", "rnap", "RELATED_TO"),
    ("horario", "rnap", "MENTIONS"), ("horario", "bioinsp", "MENTIONS"),
    ("horario", "etica", "MENTIONS"),
]

CONTRADICTIONS = [
    ("f_fecha_mia", "f_fecha_catt",
     "El grupo de WhatsApp dice 12 de diciembre; el correo oficial de la CATT dice del 8 al 10. "
     "Gana la fuente oficial: la entrega puede ser cuatro días antes de lo que tenía anotado.",
     0.9),
    ("f_dataset_protocolo", "d_rdd",
     "El protocolo registrado promete un dataset 100 % propio, pero la decisión de noviembre es "
     "preentrenar con RDD2022. Hay que actualizar el protocolo antes de la evaluación de TT1.",
     0.85),
]

ROUTINES = [
    {"title": "Resumen del domingo: pendientes de la semana",
         "prompt": "Revisa mi memoria y dame, en una lista corta, las entregas y exámenes de los "
                "próximos siete días con su fecha, y lo que dejé a medias la semana pasada.",
         "schedule": "0 20 * * 0"},
    {"title": "Repaso antes del parcial de Redes Neuronales",
         "prompt": "Con mis notas de Redes Neuronales, hazme cinco preguntas tipo examen sobre "
                "retropropagación, convoluciones y atención, y dime dónde estoy flojo.",
         "schedule": "0 21 3 12 *"},
]


def main() -> int:
    ids: dict[str, str] = {}
    with httpx.Client(timeout=30.0) as client:
        try:
            client.get(f"{MEMORY_URL}/health").raise_for_status()
        except httpx.HTTPError:
            print("La memoria no responde en :8001. Levanta antes `python scripts/dev_stack.py`.")
            return 1

        def post(url: str, payload: dict) -> dict:
            response = client.post(url, json=payload)
            response.raise_for_status()
            return response.json()

        print("Notas:")
        for node in NODES:
            payload = {
                "object_type": node["type"], "title": node["title"], "content": node["content"],
                "author": AUTHOR, "importance": node.get("importance", 0.5),
                "confidence": node.get("confidence", 0.7), "status": node.get("status", "active"),
                "metadata": {"contexto": "ESCOM · Ingeniería en IA · 7.º semestre"},
                "on_duplicate": "force_new",
            }
            if "source" in node:
                payload["source"] = node["source"]
            ids[node["key"]] = post(f"{MEMORY_URL}/api/v1/memory/ingest", payload)["node_id"]
            print(f"  + {node['title']}")

        print("Versiones del objetivo del TT:")
        objective_id = None
        for text in TT_OBJECTIVE_VERSIONS:
            payload = {
                "object_type": "note", "title": "Objetivo general del Trabajo Terminal",
                "content": text, "author": AUTHOR, "importance": 0.9, "confidence": 0.8,
                "on_duplicate": "force_new",
            }
            if objective_id:
                payload["node_id"] = objective_id
            result = post(f"{MEMORY_URL}/api/v1/memory/ingest", payload)
            objective_id = result["node_id"]
            print(f"  v{result['version']}: {text[:60]}…")
        ids["objetivo"] = objective_id
        RELATIONS.append(("objetivo", "tt", "PART_OF"))

        print("Decisiones:")
        for decision in DECISIONS:
            result = post(f"{MEMORY_URL}/api/v1/cognitive/decision", {
                "title": decision["title"], "content": decision["content"],
                "rationale": decision["rationale"], "author": AUTHOR,
                "evidence_node_ids": [ids[k] for k in decision["evidence"]],
                "affected_node_ids": [ids[k] for k in decision["affects"]],
                "confidence": decision["confidence"], "importance": decision["importance"],
            })
            ids[decision["key"]] = result["node_id"]
            print(f"  + {decision['title']}")

        for source, target, relation in RELATIONS:
            post(f"{MEMORY_URL}/api/v1/memory/relation", {
                "source_id": ids[source], "target_id": ids[target], "relation_type": relation,
            })
        for node_a, node_b, rationale, confidence in CONTRADICTIONS:
            post(f"{MEMORY_URL}/api/v1/memory/relation", {
                "source_id": ids[node_a], "target_id": ids[node_b], "relation_type": "CONTRADICTS",
                "metadata": {"rationale": rationale, "confidence": confidence},
            })
        print(f"Relaciones: {len(RELATIONS)} + {len(CONTRADICTIONS)} contradicciones")

        load_reasoning_episode(post, ids)
        print("Episodio de razonamiento: comparación de detectores para el TT")

        for routine in ROUTINES:
            try:
                post(f"{AGENTS_URL}/api/v1/agents/routines",
                     {**routine, "timezone": "America/Mexico_City"})
                print(f"Rutina: {routine['title']}")
            except httpx.HTTPError as exc:
                print(f"Rutina omitida ({routine['title']}): {exc}")

    print(f"\nListo: {len(ids)} objetos en la memoria. Guía: docs/demo/guia-demo.md")
    return 0


def load_reasoning_episode(post, ids: dict[str, str]) -> None:
    """Un episodio Planner → Executor → Reviewer que termina en la decisión de YOLOv8s."""
    episode_id = str(uuid.uuid4())
    post(f"{MEMORY_URL}/api/v1/thinking/episodes", {
        "episode_id": episode_id, "correlation_id": episode_id, "agent": "AgentsService",
        "goal": "Comparar detectores para baches en tiempo real en un celular de gama media",
    })
    steps = [
        {"kind": "plan", "input": "¿Qué detector conviene para el TT?",
             "output": "1) Buscar en la memoria las pruebas de YOLOv8s y Faster R-CNN. "
                    "2) Comparar mAP@0.5 y FPS contra el requisito de 15 FPS. 3) Recomendar.",
             "refs": ["q_modelo"]},
        {"kind": "execute", "capability_name": "memory.search",
             "input": "pruebas de detectores baches mAP FPS",
             "output": "YOLOv8s: 0.61 mAP@0.5, 23 FPS. Faster R-CNN: 0.64 mAP@0.5, 4 FPS.",
             "refs": ["ev_yolo", "ev_frcnn"]},
        {"kind": "review", "approved": True,
             "feedback": "La comparación usa el mismo conjunto de validación y el mismo celular; es "
                      "justa. Falta medir de noche, queda como hipótesis aparte.",
             "output": "Aprobado", "refs": ["h_lluvia"]},
        {"kind": "conclude",
             "output": "Recomiendo YOLOv8s: cumple tiempo real y pierde solo 3 puntos de mAP.",
             "refs": ["d_yolo"]},
    ]
    for index, step in enumerate(steps):
        post(f"{MEMORY_URL}/api/v1/thinking/episodes/{episode_id}/steps", {
            "step_id": str(uuid.uuid4()), "step_index": index, "kind": step["kind"],
            "input": step.get("input"), "output": step.get("output"),
            "capability_name": step.get("capability_name"), "approved": step.get("approved"),
            "feedback": step.get("feedback"), "knowledge_refs": [ids[k] for k in step["refs"]],
        })
    post(f"{MEMORY_URL}/api/v1/thinking/episodes/{episode_id}/close", {
        "status": "completed",
        "final_output": "YOLOv8s como detector del TT; medir aparte el efecto de la lluvia sintética.",
    })


if __name__ == "__main__":
    sys.exit(main())
