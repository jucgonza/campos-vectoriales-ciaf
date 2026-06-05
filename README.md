# Campos Vectoriales - CIAF 2026

## Integrantes
- Juan Carlos González Ruiz - ID: 1087560642

---

## Descripción del proyecto

Este proyecto implementa el análisis numérico y visual de campos vectoriales en Python, utilizando:

- Teorema de Green
- Campos conservativos
- Teorema de Stokes

Se realizan cálculos analíticos y numéricos, junto con visualización gráfica.

---

## ⚙️ Instalación

1. Clonar o descargar el repositorio

2. Crear entorno virtual (opcional pero recomendado):

```
python3 -m venv venv
source venv/bin/activate
```

3. Instalar dependencias:

```
pip install -r requirements.txt
```

---

## Uso del proyecto

### Ejecutar cálculos principales:

```
python3 src/vector_engine.py
```

### Generar figuras:

```
python3 src/visualizacion.py
```

---

## Pruebas (usando assert)

Ejecutar pruebas:

```
python3 tests/test_vector_engine.py
```

---

## 📊 Tabla de resultados

| Método        | Analítico | Numérico | Error aproximado |
|--------------|----------|----------|------------------|
| Green        | 24π      | ~24π     | < 0.01           |
| Conservativo | 3        | ~3       | ~0               |
| Stokes       | 4π       | ~4π      | < 0.01           |

---

## 📈 Figuras generadas

### Figura 1: Campo vectorial (Green)
![Green](output/fig_green.png)

---

### Figura 2: Curvas de nivel y gradiente
![Potencial](output/fig_potencial.png)

---

### Figura 3: Superficie 3D (Stokes)
![Stokes](output/fig_stokes.png)

---

## Notas

- Cálculos con SciPy
- Visualización con Matplotlib
- Pruebas con assert

---

##  Autoría
Proyecto académico - CIAF 2026