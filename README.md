# Electoral Sentiment Analysis - Colombia

Este proyecto tiene como objetivo analizar la opinión pública en redes sociales en el contexto electoral colombiano mediante técnicas de web scraping y análisis de sentimiento.

El repositorio integra dos componentes principales:

1. Extracción de datos desde la red social X (Twitter)
2. Construcción de variables digitales para modelado electoral

Ambas tareas comparten el mismo pipeline de recolección de datos, pero difieren en los enfoques analíticos aplicados.

---


## Tarea 1: X Scraping y Análisis de Sentimiento

### Recolección de datos

Se implementó un scraper utilizando Playwright con navegador Edge en modo persistente, permitiendo el acceso a X mediante credenciales reales.

La consulta utilizada fue:

elecciones Colombia since:2022-01-01 until:2022-12-31 lang:es

Los datos recolectados incluyen:

- Fecha del tuit
- Texto del tuit
- Usuario
- Likes
- Retweets

El proceso de scraping fue diseñado para ser incremental, evitando duplicados y reduciendo el riesgo de bloqueo por parte de la plataforma.

---

### Preprocesamiento

Se realizó limpieza del texto eliminando:

- URLs
- menciones (@usuario)
- caracteres especiales
- saltos de línea

Este paso es fundamental para mejorar la calidad del análisis de sentimiento.

---

### Análisis de sentimiento

Se implementó un modelo basado en VADER (Valence Aware Dictionary and sEntiment Reasoner), el cual permite obtener:

- Un puntaje continuo de sentimiento en el rango [-1, 1]
- Una clasificación categórica:
  - Positivo
  - Neutro
  - Negativo

---

### Variables construidas

A partir de los datos recolectados se construyeron las siguientes variables:

#### 1. Puntuación de sentimiento
Valor continuo que representa la orientación emocional del texto.

#### 2. Tasa de interacción
Promedio de interacciones por tuit:

interacción = likes + retweets


#### 3. Volumen de tuits
Número total de publicaciones recolectadas.

#### 4. Índice de polarización
Medido como la desviación estándar del sentimiento:

polarización = std(sentiment_score)



---

### Modelo conceptual

Las variables digitales construidas se integran en el siguiente modelo:

Voto = f(características electorales + características demográficas + características digitales)


Donde las características digitales incluyen:

- Sentimiento promedio
- Interacción
- Volumen de tuits
- Polarización

---

## Tarea 2: Modelo Electoral con Tweets

En esta segunda fase del proyecto se amplía el análisis incorporando variables digitales más avanzadas que permiten aproximar el comportamiento electoral a partir del discurso en redes sociales. A diferencia de la primera tarea, no solo se analiza el sentimiento general, sino que se incluyen dimensiones como las narrativas del discurso y su evolución en el tiempo.

Se implementó un enfoque de detección de narrativas utilizando representaciones TF-IDF y clustering con K-Means, lo que permitió identificar tres tipos principales de discurso: uno asociado a información política y actores institucionales, otro relacionado con opiniones generales sobre el proceso electoral en Colombia, y un tercero vinculado a contenido informativo de carácter internacional. Estas narrativas evidencian que la conversación digital no es homogénea, sino que combina información, opinión y contexto regional.

El análisis de interacción muestra que las narrativas asociadas a opiniones generan mayor engagement, mientras que el contenido informativo presenta menor nivel de respuesta por parte de los usuarios. Esto sugiere que los discursos con mayor carga subjetiva tienden a tener mayor impacto en la audiencia.

Adicionalmente, el análisis de sentimiento fue adaptado a un enfoque político, permitiendo clasificar los tweets en términos de apoyo, rechazo o neutralidad. Esto facilita la interpretación del discurso como una aproximación al comportamiento electoral, más allá de una simple medición emocional.

En términos temporales, los datos se agruparon a nivel semanal. Sin embargo, todos los tweets se concentran en una única semana a finales de diciembre de 2022, lo que limita el análisis de tendencias. A pesar de esto, se observa un sentimiento promedio negativo y un nivel moderado de interacción, lo cual es consistente con un contexto de discusión crítica en redes sociales.

A partir de estas variables, se propone un modelo conceptual en el que el comportamiento de voto se explica como una función de características electorales, demográficas y digitales. Dentro de estas últimas se incluyen el sentimiento político, la interacción, el volumen de tweets, las narrativas del discurso y su dinámica temporal, lo que permite integrar información en tiempo real al análisis electoral.

Finalmente, se reconoce que el tamaño de la muestra es reducido y que no se cuenta con información geográfica, lo que limita el alcance de los resultados. No obstante, la metodología desarrollada es escalable y puede ser aplicada a conjuntos de datos más amplios para obtener conclusiones más robustas.

---

## Reproducibilidad

### 1. Crear entorno virtual

python -m venv venv
venv\Scripts\actívate


### 2. Instalar dependencias

pip install -r requirements.txt

### 3. Ejecutar scraping

python src/scraping/x_scraper.py

### 4. Ejecutar análisis

Abrir:

notebooks/01_x_scraping.ipynb

## Resultados del análisis de la primera tarea. 

A partir del conjunto de datos recolectado, se obtuvieron los siguientes resultados:

- Volumen de tuits: 26
- Tasa de interacción promedio: 16.5
- Índice de polarización: 0.242

### Distribución del sentimiento

La proporción de sentimiento en los tuits analizados es:

- Neutro: 57.7%
- Negativo: 42.3%
- Positivo: 0%

### Interpretación

Los resultados evidencian que la mayoría de los tuits presentan un tono neutral, lo cual es consistente con contenido informativo o noticioso relacionado con el contexto electoral. Sin embargo, se observa una proporción significativa de mensajes negativos (42.3%), lo que sugiere la presencia de críticas, desconfianza institucional o desacuerdo político en el discurso digital.

La ausencia de sentimiento positivo puede estar asociada a la naturaleza del debate político en redes sociales, donde predominan las opiniones críticas sobre las favorables.

En términos de interacción, el promedio de 16.5 indica un nivel moderado de engagement, lo que sugiere que algunos contenidos logran captar la atención de los usuarios, aunque no de forma masiva.

Por otro lado, el índice de polarización (0.242) refleja una dispersión moderada del sentimiento. Esto indica que, si bien existe cierta variabilidad en las opiniones, no se observa una polarización extrema en el conjunto analizado. En otras palabras, el discurso no está completamente dividido entre posturas opuestas, sino que mantiene un componente neutral relevante.

### Limitaciones

Es importante señalar que el tamaño de la muestra es reducido, por lo que estos resultados pueden ser engañosos debido a la cantidad de tweets que fueron analizados. Por lo que si queremos tener resultados mas confiables deberíamos tener una cantidad mayor de tweets. 

### Autor

Miguel Ángel Hernández Vargas
