# VL Consulting Partners — Proyecto Web Independiente

Proyecto web corporativo independiente generado modularmente con **Web Studio AI (Fase 04)**.

## Ejecución Local (Sin dependencias externas)

Puede abrir `index.html` directamente en cualquier navegador moderno o servirlo con un servidor estático local:

```bash
# Opción 1: Python 3
python -m http.server 8080

# Opción 2: Node.js
npx serve .
```

Luego abra `http://localhost:8080/` en su navegador.

## Estructura del Proyecto

- `index.html`: Sitio completo ensamblado, autocontenido y responsive.
- `components/`: Los 10 módulos fuente independientes (`01_design_system.css` a `10_integrations.js`).
- `GENERATIVE_MANIFEST.json`: Trazabilidad completa de qué bloques fueron generados por IA, qué componentes fueron reutilizados y qué código fue ensamblado programáticamente.
- `SPECIFICATION.md`: Especificación funcional y referencias integradas.
