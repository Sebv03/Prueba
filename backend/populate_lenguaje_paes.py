# backend/populate_lenguaje_paes.py
"""
Script para poblar la base de datos con conceptos y recursos de Lenguaje y Comunicación - PAES
Este script crea conceptos pedagógicos y recursos remediales relacionados con la prueba PAES de Lenguaje.
"""
import sys
from pathlib import Path

# Agregar el directorio raíz al path
sys.path.insert(0, str(Path(__file__).parent))

from sqlalchemy.orm import Session
from app.db.session import SessionLocal
from app.crud import crud_concepto, crud_recurso, crud_recurso_concepto
from app.schemas.concepto import ConceptoCreate
from app.schemas.recurso import RecursoCreate

def create_lenguaje_conceptos(db: Session):
    """Crea los conceptos de Lenguaje y Comunicación - PAES"""
    
    conceptos_data = [
        # COMPRENSIÓN LECTORA
        {
            "nombre": "Comprensión Lectora Literal",
            "descripcion": "Capacidad de entender el significado explícito de un texto, identificando información que está directamente mencionada.",
            "categoria": "Comprensión Lectora",
            "nivel": "1°-4° medio"
        },
        {
            "nombre": "Comprensión Lectora Inferencial",
            "descripcion": "Habilidad para deducir información implícita, hacer inferencias y comprender lo que el texto sugiere sin decirlo explícitamente.",
            "categoria": "Comprensión Lectora",
            "nivel": "1°-4° medio"
        },
        {
            "nombre": "Comprensión Lectora Crítica",
            "descripcion": "Capacidad de evaluar, juzgar y reflexionar sobre el contenido de un texto, identificando sesgos, intenciones y posiciones ideológicas.",
            "categoria": "Comprensión Lectora",
            "nivel": "3°-4° medio"
        },
        {
            "nombre": "Extracción de Información Explícita",
            "descripcion": "Habilidad para identificar y localizar información que aparece de forma directa en el texto.",
            "categoria": "Comprensión Lectora",
            "nivel": "1°-4° medio"
        },
        {
            "nombre": "Inferencia de Información Implícita",
            "descripcion": "Capacidad de deducir información que no está explícita pero puede inferirse del texto.",
            "categoria": "Comprensión Lectora",
            "nivel": "2°-4° medio"
        },
        
        # ANÁLISIS DE TEXTOS
        {
            "nombre": "Análisis de Textos Literarios",
            "descripcion": "Habilidad para analizar elementos literarios como género, narrador, personajes, recursos estilísticos y temática.",
            "categoria": "Análisis de Textos",
            "nivel": "1°-4° medio"
        },
        {
            "nombre": "Análisis de Textos No Literarios",
            "descripcion": "Capacidad de analizar textos informativos, argumentativos, expositivos, identificando estructura, propósito y estrategias discursivas.",
            "categoria": "Análisis de Textos",
            "nivel": "2°-4° medio"
        },
        {
            "nombre": "Identificación de Género Literario",
            "descripcion": "Habilidad para reconocer y distinguir entre géneros literarios: narrativo, lírico, dramático y sus subgéneros.",
            "categoria": "Análisis de Textos",
            "nivel": "1°-4° medio"
        },
        {
            "nombre": "Análisis de Figuras Literarias",
            "descripcion": "Reconocimiento y comprensión de recursos literarios como metáfora, comparación, personificación, hipérbole, etc.",
            "categoria": "Análisis de Textos",
            "nivel": "2°-4° medio"
        },
        {
            "nombre": "Análisis de Tipo de Texto",
            "descripcion": "Identificación y caracterización de tipos de textos: narrativo, descriptivo, expositivo, argumentativo, instructivo.",
            "categoria": "Análisis de Textos",
            "nivel": "1°-4° medio"
        },
        
        # LENGUAJE Y COMUNICACIÓN
        {
            "nombre": "Uso Correcto de Conectores",
            "descripcion": "Aplicación adecuada de conectores lógicos y textuales para establecer relaciones entre ideas.",
            "categoria": "Lenguaje",
            "nivel": "2°-4° medio"
        },
        {
            "nombre": "Cohesión y Coherencia Textual",
            "descripcion": "Comprensión de cómo los textos mantienen unidad temática y se conectan mediante recursos cohesivos.",
            "categoria": "Lenguaje",
            "nivel": "2°-4° medio"
        },
        {
            "nombre": "Vocabulario Contextual",
            "descripcion": "Habilidad para deducir el significado de palabras desconocidas a partir del contexto.",
            "categoria": "Lenguaje",
            "nivel": "1°-4° medio"
        },
        {
            "nombre": "Morfología y Formación de Palabras",
            "descripcion": "Reconocimiento de morfemas, raíces, prefijos, sufijos y procesos de formación de palabras.",
            "categoria": "Lenguaje",
            "nivel": "3°-4° medio"
        },
        {
            "nombre": "Reglas Ortográficas Básicas",
            "descripcion": "Aplicación de reglas ortográficas: uso de b/v, g/j, h, acentuación, mayúsculas y minúsculas.",
            "categoria": "Lenguaje",
            "nivel": "1°-4° medio"
        },
        
        # ARGUMENTACIÓN
        {
            "nombre": "Estructura del Texto Argumentativo",
            "descripcion": "Identificación de tesis, argumentos, evidencias y conclusión en textos argumentativos.",
            "categoria": "Argumentación",
            "nivel": "3°-4° medio"
        },
        {
            "nombre": "Tipos de Argumentos",
            "descripcion": "Reconocimiento de diferentes tipos de argumentos: de autoridad, por ejemplos, por analogía, lógicos, emocionales.",
            "categoria": "Argumentación",
            "nivel": "3°-4° medio"
        },
        {
            "nombre": "Falacias Argumentativas",
            "descripcion": "Identificación de razonamientos erróneos y falacias comunes en textos argumentativos.",
            "categoria": "Argumentación",
            "nivel": "4° medio"
        },
        
        # COMUNICACIÓN
        {
            "nombre": "Estrategias Discursivas",
            "descripcion": "Reconocimiento de estrategias retóricas utilizadas por los emisores para persuadir, informar o convencer.",
            "categoria": "Comunicación",
            "nivel": "3°-4° medio"
        },
        {
            "nombre": "Propósito Comunicativo",
            "descripcion": "Identificación de la intención del emisor: informar, persuadir, entretener, expresar, instruir.",
            "categoria": "Comunicación",
            "nivel": "1°-4° medio"
        },
        {
            "nombre": "Registro y Nivel de Lenguaje",
            "descripcion": "Reconocimiento de diferentes niveles de lengua: culto, coloquial, formal, informal y sus contextos de uso.",
            "categoria": "Comunicación",
            "nivel": "2°-4° medio"
        }
    ]
    
    conceptos_creados = []
    for concepto_data in conceptos_data:
        try:
            # Verificar si ya existe
            concepto_existente = crud_concepto.get_concepto_by_nombre(db, nombre=concepto_data["nombre"])
            if concepto_existente:
                print(f"  ⚠️  Concepto '{concepto_data['nombre']}' ya existe, saltando...")
                conceptos_creados.append(concepto_existente)
                continue
            
            concepto_in = ConceptoCreate(**concepto_data)
            concepto = crud_concepto.create_concepto(db, concepto_in=concepto_in)
            conceptos_creados.append(concepto)
            print(f"  ✅ Concepto creado: {concepto.nombre}")
        except Exception as e:
            print(f"  ❌ Error al crear concepto '{concepto_data['nombre']}': {e}")
    
    return conceptos_creados


def create_lenguaje_recursos(db: Session, conceptos_dict):
    """Crea recursos remediales para Lenguaje y Comunicación - PAES"""
    
    recursos_data = [
        # Recursos de Comprensión Lectora
        {
            "titulo": "Comprensión Lectora - Nivel Literal e Inferencial",
            "tipo": "video_youtube",
            "url": "https://www.youtube.com/watch?v=ejemplo_comprension_literal",
            "descripcion": "Video explicativo sobre cómo comprender textos en niveles literal e inferencial. Ejemplos prácticos de preguntas PAES.",
            "duracion_minutos": 15,
            "nivel_dificultad": "básico",
            "autor": "Academia PAES",
            "conceptos": ["Comprensión Lectora Literal", "Comprensión Lectora Inferencial", "Extracción de Información Explícita"]
        },
        {
            "titulo": "Guía Completa: Comprensión Lectora PAES",
            "tipo": "pdf",
            "url": "https://ejemplo.com/guia-comprension-lectora-paes.pdf",
            "descripcion": "Guía completa con estrategias, ejercicios y preguntas tipo PAES para desarrollar la comprensión lectora.",
            "duracion_minutos": 45,
            "nivel_dificultad": "intermedio",
            "autor": "Ministerio de Educación",
            "conceptos": ["Comprensión Lectora Literal", "Comprensión Lectora Inferencial", "Comprensión Lectora Crítica"]
        },
        {
            "titulo": "Ejercicios Interactivos: Inferencias y Deducciones",
            "tipo": "ejercicio_interactivo",
            "url": "https://ejemplo.com/ejercicios-inferencias",
            "descripcion": "Plataforma interactiva con ejercicios para practicar inferencias y deducciones a partir de textos.",
            "duracion_minutos": 30,
            "nivel_dificultad": "intermedio",
            "autor": "Plataforma Educativa PAES",
            "conceptos": ["Inferencia de Información Implícita", "Comprensión Lectora Inferencial"]
        },
        
        # Recursos de Análisis de Textos
        {
            "titulo": "Análisis de Textos Literarios - PAES",
            "tipo": "video_youtube",
            "url": "https://www.youtube.com/watch?v=ejemplo_analisis_literario",
            "descripcion": "Tutorial completo sobre cómo analizar textos literarios: identificación de elementos, género, narrador, recursos estilísticos.",
            "duracion_minutos": 20,
            "nivel_dificultad": "intermedio",
            "autor": "Profesor de Lenguaje",
            "conceptos": ["Análisis de Textos Literarios", "Identificación de Género Literario", "Análisis de Figuras Literarias"]
        },
        {
            "titulo": "Figuras Literarias: Guía Visual",
            "tipo": "articulo",
            "url": "https://ejemplo.com/figuras-literarias-guia",
            "descripcion": "Artículo con explicaciones y ejemplos de las principales figuras literarias que aparecen en la PAES.",
            "duracion_minutos": 25,
            "nivel_dificultad": "básico",
            "autor": "Revista Educativa",
            "conceptos": ["Análisis de Figuras Literarias", "Análisis de Textos Literarios"]
        },
        {
            "titulo": "Análisis de Textos No Literarios para PAES",
            "tipo": "video_youtube",
            "url": "https://www.youtube.com/watch?v=ejemplo_textos_no_literarios",
            "descripcion": "Video que explica cómo analizar textos informativos y argumentativos, identificando estructura y propósito.",
            "duracion_minutos": 18,
            "nivel_dificultad": "intermedio",
            "autor": "Academia PAES",
            "conceptos": ["Análisis de Textos No Literarios", "Análisis de Tipo de Texto", "Propósito Comunicativo"]
        },
        
        # Recursos de Lenguaje
        {
            "titulo": "Conectores Lógicos: Uso y Ejercicios",
            "tipo": "ejercicio_interactivo",
            "url": "https://ejemplo.com/conectores-logicos",
            "descripcion": "Plataforma interactiva para aprender y practicar el uso correcto de conectores lógicos y textuales.",
            "duracion_minutos": 20,
            "nivel_dificultad": "básico",
            "autor": "Plataforma Educativa",
            "conceptos": ["Uso Correcto de Conectores", "Cohesión y Coherencia Textual"]
        },
        {
            "titulo": "Vocabulario Contextual: Estrategias para la PAES",
            "tipo": "articulo",
            "url": "https://ejemplo.com/vocabulario-contextual",
            "descripcion": "Artículo con técnicas para deducir el significado de palabras desconocidas usando el contexto del texto.",
            "duracion_minutos": 15,
            "nivel_dificultad": "básico",
            "autor": "Especialista en Lenguaje",
            "conceptos": ["Vocabulario Contextual", "Extracción de Información Explícita"]
        },
        {
            "titulo": "Ortografía Básica: Reglas y Ejercicios",
            "tipo": "pdf",
            "url": "https://ejemplo.com/ortografia-basica.pdf",
            "descripcion": "Guía práctica con las reglas ortográficas más importantes y ejercicios de aplicación para la PAES.",
            "duracion_minutos": 35,
            "nivel_dificultad": "básico",
            "autor": "Academia de Lenguaje",
            "conceptos": ["Reglas Ortográficas Básicas"]
        },
        {
            "titulo": "Morfología: Formación de Palabras",
            "tipo": "video_youtube",
            "url": "https://www.youtube.com/watch?v=ejemplo_morfologia",
            "descripcion": "Video educativo sobre morfemas, raíces, prefijos y sufijos en la formación de palabras del español.",
            "duracion_minutos": 22,
            "nivel_dificultad": "avanzado",
            "autor": "Profesor de Lenguaje",
            "conceptos": ["Morfología y Formación de Palabras"]
        },
        
        # Recursos de Argumentación
        {
            "titulo": "Textos Argumentativos: Estructura y Análisis",
            "tipo": "video_youtube",
            "url": "https://www.youtube.com/watch?v=ejemplo_argumentacion",
            "descripcion": "Tutorial completo sobre la estructura de textos argumentativos: tesis, argumentos, evidencias y conclusión.",
            "duracion_minutos": 25,
            "nivel_dificultad": "intermedio",
            "autor": "Academia PAES",
            "conceptos": ["Estructura del Texto Argumentativo", "Análisis de Textos No Literarios"]
        },
        {
            "titulo": "Tipos de Argumentos en la PAES",
            "tipo": "articulo",
            "url": "https://ejemplo.com/tipos-argumentos",
            "descripcion": "Artículo explicativo sobre los diferentes tipos de argumentos que aparecen en textos argumentativos de la PAES.",
            "duracion_minutos": 20,
            "nivel_dificultad": "intermedio",
            "autor": "Especialista en Argumentación",
            "conceptos": ["Tipos de Argumentos", "Estructura del Texto Argumentativo"]
        },
        {
            "titulo": "Falacias Argumentativas: Identificación y Análisis",
            "tipo": "video_youtube",
            "url": "https://www.youtube.com/watch?v=ejemplo_falacias",
            "descripcion": "Video que explica las principales falacias argumentativas y cómo identificarlas en textos de la PAES.",
            "duracion_minutos": 30,
            "nivel_dificultad": "avanzado",
            "autor": "Profesor de Lenguaje",
            "conceptos": ["Falacias Argumentativas", "Comprensión Lectora Crítica"]
        },
        
        # Recursos de Comunicación
        {
            "titulo": "Estrategias Discursivas y Retóricas",
            "tipo": "articulo",
            "url": "https://ejemplo.com/estrategias-discursivas",
            "descripcion": "Artículo sobre las principales estrategias retóricas utilizadas en textos para persuadir o convencer.",
            "duracion_minutos": 18,
            "nivel_dificultad": "intermedio",
            "autor": "Revista Educativa",
            "conceptos": ["Estrategias Discursivas", "Propósito Comunicativo"]
        },
        {
            "titulo": "Niveles de Lengua: Formal e Informal",
            "tipo": "video_youtube",
            "url": "https://www.youtube.com/watch?v=ejemplo_niveles_lengua",
            "descripcion": "Video educativo sobre los diferentes niveles de lengua y su uso apropiado en distintos contextos comunicativos.",
            "duracion_minutos": 15,
            "nivel_dificultad": "básico",
            "autor": "Academia de Lenguaje",
            "conceptos": ["Registro y Nivel de Lenguaje", "Propósito Comunicativo"]
        },
        
        # Recursos Generales
        {
            "titulo": "PAES Lenguaje: Simulacro Completo con Explicaciones",
            "tipo": "ejercicio_interactivo",
            "url": "https://ejemplo.com/simulacro-paes-lenguaje",
            "descripcion": "Simulacro completo de la prueba PAES de Lenguaje con preguntas tipo examen y explicaciones detalladas de cada respuesta.",
            "duracion_minutos": 90,
            "nivel_dificultad": "avanzado",
            "autor": "Plataforma Educativa PAES",
            "conceptos": [
                "Comprensión Lectora Literal",
                "Comprensión Lectora Inferencial",
                "Análisis de Textos Literarios",
                "Análisis de Textos No Literarios",
                "Estructura del Texto Argumentativo"
            ]
        },
        {
            "titulo": "Tips y Estrategias para la PAES de Lenguaje",
            "tipo": "video_youtube",
            "url": "https://www.youtube.com/watch?v=ejemplo_tips_paes",
            "descripcion": "Video con consejos prácticos, estrategias y técnicas para maximizar el puntaje en la prueba PAES de Lenguaje.",
            "duracion_minutos": 12,
            "nivel_dificultad": "básico",
            "autor": "Experto en PAES",
            "conceptos": [
                "Comprensión Lectora Literal",
                "Comprensión Lectora Inferencial",
                "Extracción de Información Explícita"
            ]
        }
    ]
    
    recursos_creados = []
    for recurso_data in recursos_data:
        try:
            concepto_nombres = recurso_data.pop("conceptos")
            
            # Crear el recurso
            recurso_in = RecursoCreate(
                titulo=recurso_data["titulo"],
                tipo=recurso_data["tipo"],
                url=recurso_data.get("url"),
                ruta_archivo=recurso_data.get("ruta_archivo"),
                descripcion=recurso_data.get("descripcion"),
                duracion_minutos=recurso_data.get("duracion_minutos"),
                nivel_dificultad=recurso_data.get("nivel_dificultad"),
                autor=recurso_data.get("autor"),
                activo=True
            )
            
            recurso = crud_recurso.create_recurso(db, recurso_in=recurso_in)
            
            # Asociar conceptos
            concepto_ids = []
            for nombre_concepto in concepto_nombres:
                if nombre_concepto in conceptos_dict:
                    concepto_ids.append(conceptos_dict[nombre_concepto].id)
            
            if concepto_ids:
                crud_recurso_concepto.associate_conceptos_to_recurso(
                    db,
                    recurso_id=recurso.id,
                    concepto_ids=concepto_ids,
                    relevancias=None  # Usa relevancia por defecto (1.0)
                )
            
            recursos_creados.append(recurso)
            print(f"  ✅ Recurso creado: {recurso.titulo} (conceptos: {len(concepto_ids)})")
        except Exception as e:
            print(f"  ❌ Error al crear recurso '{recurso_data['titulo']}': {e}")
            import traceback
            traceback.print_exc()
    
    return recursos_creados


def main():
    """Función principal para poblar la base de datos"""
    print("=" * 70)
    print("POBLACIÓN DE BASE DE DATOS: LENGUAJE Y COMUNICACIÓN - PAES")
    print("=" * 70)
    
    db: Session = SessionLocal()
    
    try:
        print("\n📚 PASO 1: Creando conceptos...")
        conceptos = create_lenguaje_conceptos(db)
        print(f"\n✅ Se crearon/verificaron {len(conceptos)} conceptos")
        
        # Crear diccionario para mapear nombres a objetos
        conceptos_dict = {concepto.nombre: concepto for concepto in conceptos}
        
        print("\n📦 PASO 2: Creando recursos...")
        recursos = create_lenguaje_recursos(db, conceptos_dict)
        print(f"\n✅ Se crearon {len(recursos)} recursos")
        
        print("\n" + "=" * 70)
        print("✅ PROCESO COMPLETADO EXITOSAMENTE")
        print("=" * 70)
        print(f"\n📊 Resumen:")
        print(f"   - Conceptos creados/verificados: {len(conceptos)}")
        print(f"   - Recursos creados: {len(recursos)}")
        print(f"\n💡 Los conceptos y recursos están listos para ser utilizados")
        print(f"   en el sistema de recomendación de contenido remedial.")
        
    except Exception as e:
        print(f"\n❌ Error durante la población: {e}")
        import traceback
        traceback.print_exc()
        db.rollback()
    finally:
        db.close()


if __name__ == "__main__":
    main()


