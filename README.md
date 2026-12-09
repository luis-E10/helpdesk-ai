# HelpDesk AI

**Luis Eduardo Sagastume Rodríguez · Computación en la Nube · Ing. Asalia Zavala**

Opción B del examen. El servicio analiza tickets bancarios en inglés y sugiere un departamento, una prioridad y una respuesta revisable. La prioridad se asigna mediante reglas y los casos urgentes o de baja confianza se envían a revisión humana.

**Aplicación pública:** [Abrir HelpDesk AI en Streamlit](https://appdesk-ai-luis-sagastume.streamlit.app/)

## Entrenamiento y evaluación

El cuaderno ejecutado conserva las salidas de las cinco épocas, el reporte F1, la matriz de confusión y tres pruebas con tickets redactados manualmente. La exactitud en el conjunto de prueba fue de **92,67 %**. El modelo exportado se incluye en el proyecto.

Se usa [BANKING77](https://huggingface.co/datasets/PolyAI/banking77) de PolyAI bajo CC BY 4.0. El cuaderno agrupa las intenciones en cinco departamentos y divide los textos únicos en 80/20. La limpieza y el vocabulario quedan integrados en el modelo.

## Ejecución local

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

## Publicación

Sube los cinco archivos esenciales a un repositorio público. En Streamlit Community Cloud selecciona el repositorio, la rama `main` y `app.py`. Prueba el enlace público y agrégalo arriba y en el campo **Website** de GitHub. Entrega en la plataforma académica el enlace del repositorio público.
