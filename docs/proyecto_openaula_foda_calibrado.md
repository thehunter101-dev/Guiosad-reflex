# Caso de estudio: adopción de **OpenAula 2.1**

> Documentación de ejemplo alineada con el **análisis FODA calibrado** de GUIOSAD.  
> Los valores de IS provienen de la calibración bibliográfica vigente y los criterios son los del catálogo real.  
> Este caso produce exactamente el **Dictamen B — `ADOPTAR_CON_MATICES`**.

---

## 1. Ficha del proyecto

| Campo | Valor |
|---|---|
| Software evaluado | **OpenAula 2.1** (LMS open source, ejemplo ficticio) |
| Repositorio | `https://github.com/caf-demo/openaula` |
| Organización evaluadora | Consorcio Académico FLOSS (CAF) |
| Decisor | Coordinación de Tecnología Educativa |
| Evaluadores | 2 administradores de sistemas + 1 docente referente |
| Fecha de evaluación | 2026-11-25 |
| Modo de evaluación | Híbrido IA con validación humana |
| Calibración aplicada | **#1**, ejecutada el 2026-11-16 |
| Resultado | **Tipo B — Adoptar con matices** |

---

## 2. Fundamento calibrado

GUIOSAD no usa directamente la importancia del catálogo base, sino la **IS calibrada**:

```text
rᵢ = citas pertinentes / subfactores activos
IL = cuartil de rᵢ
IS = M(IE = 3, IL)          # IE fijo = "Importante"
IR = M(ID del decisor, IS)  # matriz cartesiana
PM = media de puntajes (1..4)
```

Reglas que gobiernan el caso:

- `IR = 1` → factor **excluido**.
- `PM ≥ 3.0` → favorable; `PM < 3.0` → desfavorable.
- Interno: favorable = **Fortaleza**, desfavorable = **Debilidad**.
- Externo: favorable = **Oportunidad**, desfavorable = **Amenaza**.
- **Tipo A**: cero Debilidades y cero Amenazas.
- **Tipo B**: hay negativos, pero **todos con IR = 2** y no superan a los positivos.
- **Tipo C**: algún negativo con **IR ≥ 3**, o negativos > positivos.

### IS calibrada utilizada (calibración #1)

| Factor | IL | Ratio rᵢ | IS calibrada | Alcance del catálogo |
|---|---:|---:|---|---|
| TEC-04 Fiabilidad | 3 | 7.00 | Importante (3) | Externo |
| ORG-05 Apoyo de la alta dirección | 3 | 12.00 | Importante (3) | Interno |
| ORG-06 Bloqueo de proveedores | 4 | 28.00 | Importante (3) | Externo |
| ECO-01 Coste total de propiedad | 4 | 17.00 | Importante (3) | Interno |
| TEC-01 Compatibilidad | 1 | 3.00 | Opcional (2) | Externo |
| ORG-07 Soporte | 2 | 5.17 | Opcional (2) | Configurable → **Interno** |

> En esta calibración la IS calculada coincide con la IS base en los 18 factores.  
> El análisis sigue siendo **calibrado** porque los valores se leen de `factor_calibracion`, no del catálogo base.

---

## 3. Pasos 1 y 2 — Importancia relativa decidida

El decisor asignó `ID` usando la escala `1=Irrelevante, 2=Opcional, 3=Importante, 4=Fundamental`.

| Factor | IS cal | ID | IR = M(ID, IS) | Resultado |
|---|---:|---:|---:|---|
| TEC-04 Fiabilidad | 3 | 2 | **2** | Relevante (Opcional) |
| ORG-05 Apoyo de la alta dirección | 3 | 2 | **2** | Relevante (Opcional) |
| ORG-06 Bloqueo de proveedores | 3 | 2 | **2** | Relevante (Opcional) |
| ECO-01 Coste total de propiedad | 3 | 3 | **3** | Relevante (Importante) |
| TEC-01 Compatibilidad | 2 | 1 | **1** | **Excluido** |
| ORG-07 Soporte | 2 | 2 | **2** | Relevante (Opcional), alcance elegido: Interno |

**5 factores relevantes · 1 excluido · 0 pendientes.**

---

## 4. Pasos 3 y 4 — Evidencia y puntajes

Escala: `1=No cumple`, `2=Desconozco`, `3=Cumple parcialmente`, `4=Cumple`.

### TEC-04 · Fiabilidad — IR 2, Externo

| Subfactor | Criterio | Puntaje | Evidencia / justificación |
|---|---|---:|---|
| TEC-04-01 | El software es fiable y estable | 4 | 12 meses de bitácoras sin incidentes críticos; SLA interno 99.9 %. |
| TEC-04-02 | Buen historial en errores de seguridad | 3 | CVEs publicados, parcheados en menos de 30 días; sin incidentes abiertos. |
| TEC-04-03 | Más flexible que la solución propietaria | 3 | Arquitectura de plugins, pero requiere mantenimiento interno. |
| TEC-04-04 | Más confiable que la solución propietaria | 4 | Comparativa de disponibilidad: 99.9 % vs 98.2 % del sistema actual. |
| TEC-04-05 | Variedad de funciones de control de acceso | 3 | RBAC por roles y LDAP; falta auditoría fina por curso. |

**PM = (4+3+3+4+3)/5 = 3.40 ≥ 3.0 → Oportunidad.**

### ORG-05 · Apoyo de la alta dirección — IR 2, Interno

| Subfactor | Criterio | Puntaje | Evidencia / justificación |
|---|---|---:|---|
| ORG-05-01 | La alta dirección apoya la adopción exitosa de este software | 2 | Hay manifestaciones verbales de interés, pero no hay acta, presupuesto ni patrocinador formal asignado. Se **desconoce** el respaldo real. |

**PM = 2.00 < 3.0 → Debilidad.**

### ORG-06 · Bloqueo de proveedores — IR 2, Externo

| Subfactor | Criterio | Puntaje | Evidencia / justificación |
|---|---|---:|---|
| ORG-06-01 | El software reduce las dependencias de los proveedores | 2 | Licencia abierta verificada, pero continúa vigente un contrato de hosting propietario. No hay medición de reducción efectiva de dependencia. |

**PM = 2.00 < 3.0 → Amenaza.**

### ECO-01 · Coste total de propiedad — IR 3, Interno

| Subfactor | Criterio | Puntaje | Evidencia / justificación |
|---|---|---:|---|
| ECO-01-01 | Poco probable que haya costos ocultos | 4 | Presupuesto de migración cerrado; sin licencias por usuario. |
| ECO-01-02 | Menos costoso que la alternativa propietaria | 4 | TCO a 3 años: 42 % inferior al contrato actual. |

**PM = 4.00 ≥ 3.0 → Fortaleza.**  
Al ser `IR = 3`, esta fortaleza es relevante y no activa por sí sola el Tipo C.

### ORG-07 · Soporte — IR 2, Interno (configurable)

| Subfactor | Criterio | Puntaje | Evidencia / justificación |
|---|---|---:|---|
| ORG-07-01 | Soporte de la comunidad disponible | 4 | Foro activo, respuesta media inferior a 24 h. |
| ORG-07-02 | Soporte de expertos/consultores externos | 4 | Tres consultores certificados disponibles en la región. |
| ORG-07-03 | Soporte comercial 24/7/365 | 3 | Existe soporte comercial, pero solo en horario laboral. |
| ORG-07-04 | Desarrolladores internos que conocen el software | 4 | Dos ingenieras con experiencia en el código. |
| ORG-07-05 | Soporte comercial para personalización | 3 | Disponible para módulos principales; no para desarrollos a medida. |
| ORG-07-06 | Fácil contratación de personal de la comunidad | 4 | Oferta de perfiles verificada en dos convocatorias recientes. |

**PM = (4+4+3+4+3+4)/6 = 3.67 ≥ 3.0 → Fortaleza.**

### TEC-01 · Compatibilidad — IR 1, Excluido

Con `IS = 2` e `ID = 1`, la matriz da `IR = M(1,2) = 1`.  
El factor queda **excluido del análisis FODA** y No se registran puntajes en sus 8 subfactores (`TEC-01-01 … TEC-01-08`).

---

## 5. Paso 5 — Matriz FODA calibrada

| Cuadrante | Factores | Detalle |
|---|---|---|
| **Fortalezas** (interno, PM ≥ 3) | ECO-01 (IR 3), ORG-07 (IR 2) | TCO 42 % menor; equipo interno con soporte y comunidad sólida. |
| **Oportunidades** (externo, PM ≥ 3) | TEC-04 (IR 2) | Fiabilidad y estabilidad superiores a la solución propietaria. |
| **Debilidades** (interno, PM < 3) | ORG-05 (IR 2) | Falta de patrocinio formal de la alta dirección. |
| **Amenazas** (externo, PM < 3) | ORG-06 (IR 2) | Persiste dependencia de hosting propietario sin medición de reducción. |
| **Excluidos** | TEC-01 (IR 1) | Compatibilidad no relevante para este decisor. |

Conteo: **2 Fortalezas · 1 Oportunidad · 1 Debilidad · 1 Amenaza · 1 Excluido**.

---

## 6. Paso 6 — Dictamen ejecutivo

```text
Dictamen: B
Código:   ADOPTAR_CON_MATICES
Título:   Adoptar con matices
```

> Es posible adoptar con matices. Se detectaron Debilidades y/o Amenazas únicamente en factores de importancia relativa Opcional; se sugiere revisar los criterios que no alcanzan lo mínimo requerido.

### Por qué es B y no A ni C

| Regla | Evaluación del caso |
|---|---|
| ¿Hay negativos? | Sí: ORG-05 (Debilidad) y ORG-06 (Amenaza). → **Descarta A**. |
| ¿Algún negativo con IR ≥ 3? | No: ambos tienen IR = 2. → **Descarta C**. |
| ¿Negativos > positivos? | No: 2 negativos vs 3 positivos. → **Descarta C**. |
| Conclusión | Negativos solo en IR = 2 y en menor número → **Tipo B**. |

---

## 7. Plan de mitigación (acciones priorizadas)

Las acciones se enfocan en los dos factores desfavorables. Al tener **IR = 2**, la prioridad es **Media**, no Alta.

| # | Factor | Tipo | Acción | Responsable | Plazo | Evidencia esperada |
|---:|---|---|---|---|---|---|
| 1 | ORG-05 | Debilidad | Formalizar el patrocinio: acta de aprobación, nombre del sponsor y partida presupuestaria. | Dirección de Tecnología | 15 días | Acta firmada y presupuesto asignado. |
| 2 | ORG-06 | Amenaza | Levantar inventario de dependencias de proveedor y piloto de migración de hosting a infraestructura abierta. | Infraestructura | 30 días | Matriz de dependencias y resultado del piloto. |
| 3 | ORG-07 | Fortaleza | Mantener el convenio con consultores y documentar los contactos internos. | Coordinación Académica | Continuo | Directorio actualizado de soporte. |
| 4 | ECO-01 | Fortaleza | Revalidar el TCO a 12 meses con costos reales de migración. | Finanzas | 90 días | Reporte de TCO real vs estimado. |

---

## 8. Verificación numérica y reproducibilidad

Para reproducir el caso en GUIOSAD:

1. Crear la evaluación **OpenAula 2.1** con la calibración vigente #1.
2. En pasos 1–2 asignar los IDs de la sección 3.
3. En pasos 3–4 cargar los puntajes de la sección 4.
4. El paso 5 debe mostrar el conteo FODA indicado.
5. El paso 6 debe devolver `B / ADOPTAR_CON_MATICES`.

Cálculos comprobados con `guiospro.core.evaluator.evaluate()`:

| Factor | IS | ID | IR | PM | FODA |
|---|---:|---:|---:|---:|---|
| TEC-04 | 3 | 2 | 2 | 3.40 | Oportunidad |
| ORG-05 | 3 | 2 | 2 | 2.00 | Debilidad |
| ORG-06 | 3 | 2 | 2 | 2.00 | Amenaza |
| ECO-01 | 3 | 3 | 3 | 4.00 | Fortaleza |
| TEC-01 | 2 | 1 | 1 | — | Excluido |
| ORG-07 | 2 | 2 | 2 | 3.67 | Fortaleza |

```text
relevantes = 5
pendientes = 0
dictamen   = B
```

---

## 9. Sensibilidad: cuándo pasaría a Tipo C

Si el decisor cambiara `ORG-05` de `ID = 2` a `ID = 3`:

```text
IR = M(3, IS = 3) = 3
```

Aparecería una **Debilidad con IR ≥ 3** y el dictamen cambiaría a:

```text
Dictamen: C
Código:   ANALIZAR_O_POSPONER
```

Esto confirma que el caso respeta la regla crítica del análisis calibrado: el umbral `IMPORTANT_LEVEL = 3` se aplica sobre la importancia **relativa calculada**, no sobre la IS aislada.
