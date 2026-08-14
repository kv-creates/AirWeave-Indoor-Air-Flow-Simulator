# AirWeave Indoor Air Flow Simulator

## AirWeave Indoor Air Flow

Graph-based airflow and ventilation planning simulator for classrooms and laboratories.

```mermaid
flowchart LR
I[Input signals] --> E[Local intelligence] --> O[Explainable output] --> H[Human review]
```

## Run

```bash
python -m pip install -r requirements.txt
python run.py
```

Creates `artifacts/ventilation_plan.csv`. All included values are synthetic. This is a research prototype, not a certified medical, security, aerospace, education, building, scientific, or robotic-control system. Validate it with domain experts before deployment.

## License

MIT
