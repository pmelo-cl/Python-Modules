<div align="center">

# Python Modules

**Del primer `print` a decoradores y Pydantic: la serie completa de módulos de Python de 42**

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white) ![42 Madrid](https://img.shields.io/badge/42-Madrid-000000?logo=42&logoColor=white) ![Nota 42](https://img.shields.io/badge/Nota-100%2F100-success)

</div>

> *Este proyecto ha sido creado como parte del currículo de 42 por pmelo-cl.*

| | |
|:--|:--|
| **Tipo** | Proyecto del Common Core · Milestone 2 |
| **Lenguaje** | Python 3.10+ (`flake8` + `mypy`) |
| **Estructura** | 11 módulos (`python_module_00` … `python_module_10`) con ejercicios independientes |
| **Nota** | 100/100 |

## Descripción

Serie de módulos que recorre Python de forma progresiva, desde la sintaxis básica hasta temas avanzados de orientación a objetos, módulos y programación funcional. Cada módulo es una narrativa propia (un jardín, un sistema de juego, un archivo antiguo, una estación espacial…) dividida en ejercicios autocontenidos.

## Contenido

| Módulo | Tema | Ejercicios |
|:--:|:--|:--|
| **00** | Fundamentos: funciones, bucles, recursión | `ft_hello_garden` · `ft_plot_area` · `ft_harvest_total` · `ft_plant_age` · `ft_water_reminder` · `ft_count_harvest_*` (iterativo y recursivo) · `ft_garden_summary` · `ft_seed_inventory` |
| **01** | Clases y objetos, encapsulación, herencia | `ft_garden_intro` · `ft_garden_data` · `ft_plant_growth` · `ft_plant_factory` · `ft_garden_security` · `ft_plant_types` · `ft_garden_analytics` |
| **02** | Excepciones: captura, personalizadas, `finally`, `raise` | `ft_first_exception` … `ft_garden_manager` |
| **03** | Estructuras de datos: tuplas, conjuntos, diccionarios, generadores, comprensiones | `ft_command_quest` · `ft_score_analytics` · `ft_coordinate_system` · `ft_achievement_tracker` · `ft_inventory_system` · `ft_data_stream` · `ft_analytics_dashboard` |
| **04** | Archivos y flujos (`open`, `with`, `stdin/stderr`) | `ft_ancient_text` · `ft_archive_creation` · `ft_stream_management` · `ft_vault_security` · `ft_crisis_response` |
| **05** | Polimorfismo y clases abstractas (ABC) | `stream_processor` · `data_stream` · `nexus_pipeline` |
| **06** | Módulos, paquetes e importaciones (incluidas dependencias circulares) | paquete `alchemy/` · `ft_circular_curse` · `ft_import_transmutation` · `ft_pathway_debate` · `ft_sacred_scroll` |
| **07** | Diseño orientado a objetos: motor de cartas con patrones *Factory* y *Strategy* | `Card`, `CreatureCard`, `Deck`, `SpellCard`, `ArtifactCard`, `EliteCard`, `CardFactory`, `GameEngine`, `GameStrategy`… |
| **08** | Entornos virtuales y configuración con variables de entorno (`python-dotenv`) | `construct` · `loading` · `oracle` |
| **09** | Validación de datos con **Pydantic** | `space_station` · `alien_contact` · `space_crew` |
| **10** | Programación funcional: `lambda`, orden superior, *closures*, `functools`, decoradores | `lambda_spells` · `higher_magic` · `scope_mysteries` · `functools_artifacts` · `decorator_mastery` |

## Instrucciones

```bash
git clone https://github.com/pmelo-cl/Python-Modules.git
cd Python-Modules/python_module_03/ex0
python3 ft_command_quest.py arg1 arg2
```

Los módulos 08 y 09 requieren dependencias externas:

```bash
python3 -m venv venv && source venv/bin/activate
pip install python-dotenv pydantic
```

Cada ejercicio se ejecuta de forma independiente; algunos incluyen un `main.py` de demostración.

## Calidad de código

- Anotaciones de tipo completas y *docstrings*.
- Cumple `flake8` y pasa `mypy` con los flags del subject.

## Qué aprendí

- Modelar dominios con clases, ABC y patrones de diseño.
- Gestión explícita de errores y de recursos (`with`, `finally`).
- Organización de paquetes y resolución de importaciones circulares.
- Validación declarativa con Pydantic y configuración por entorno.

## Recursos

- [Documentación oficial de Python](https://docs.python.org/3/) · [PEP 8](https://peps.python.org/pep-0008/) · [PEP 484](https://peps.python.org/pep-0484/) · [PEP 257](https://peps.python.org/pep-0257/)
- [Pydantic](https://docs.pydantic.dev) · [python-dotenv](https://pypi.org/project/python-dotenv/)

<!-- TODO: si usaste IA en este proyecto, descríbelo aquí (42 lo exige en la sección de recursos). -->

## Autoría

**Pau Meló Climent** · [@pmelo-cl](https://github.com/pmelo-cl) · [LinkedIn](https://linkedin.com/in/pau-mel%C3%B3-climent-b6b42b254)

Progreso completo del Common Core: [42Cursus](https://github.com/pmelo-cl/42Cursus)
