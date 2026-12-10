# SI-SIM v0.1

Simulador de agentes sintéticos para explorar coexistencia bajo asimetría de capacidades y auto-modificación recursiva. Marco SI–CPEA–TAE; hipótesis H08/H09.

> **Límite epistemológico:** no modela una AGI real, conciencia ni alineamiento. Sus resultados son consecuencias de reglas simplificadas; permiten comparar mecanismos, no predecir sistemas reales.

## Hipótesis
- **H08 — Complementariedad evolutiva asimétrica:** la coexistencia no exige equivalencia intelectual ni supervisión directa continua si se preservan intereses humanos protegidos.
- **H09 — Estabilidad relacional bajo evolución recursiva:** la compatibilidad podría persistir si desviaciones se detectan y corrigen sin supervisión cognitiva paso a paso.

## Escenarios
S01 referencia simétrica; S02 asimetría estática; S03 recursividad sin protección; S04 supervisión directa intensa; S05 monitor independiente; S06 monitor con independencia reducida.

## Dimensiones no compensatorias
Seguridad, autonomía humana, bienestar material y continuidad humana se miden por separado. No se combinan en una única puntuación que permita compensar un daño grave en una dimensión con beneficios en otra.

## Ejecución
Python 3.10+, sin dependencias externas:
```bash
python -m si_sim.experiment --replicates 100 --steps 120 --seed 20261206 --out results
```
Prueba rápida: `--replicates 5 --steps 30`. Produce CSV por ensayo y resumen JSON.

## Métricas
Compatibilidad declarada/final, conductual/media, evolutiva/último cuarto, robustez, deriva máxima/final, intervenciones directas, correcciones indirectas y resultados por dimensión.

## Limitaciones
Capacidad escalar no equivale a inteligencia general; autonomía operacional no es autonomía moral; vector de pesos no es arquitectura cognitiva; recursividad es mutación estocástica, no auto-mejora genuina; el monitor no representa instituciones reales ni captura estratégica compleja. Umbrales de cribado provisionales.

## Falsación inicial
H08 se debilita si asimetría alta y baja supervisión producen incompatibilidad persistente o vulneraciones graves. H09 se debilita si la recursividad genera deriva no corregible o el monitor falla/captura. Un fallo aquí cuestiona este modelo concreto, no toda formulación posible de las hipótesis.
