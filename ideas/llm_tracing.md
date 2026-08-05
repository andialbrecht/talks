# LLM Tracing

- in der Entwicklung: einfaches Tracing des Agenten/LLM-Verhalten mit agent.to_web() von pydantic
  - zeigt schnell und mit einer Zeile, *was* das LLM tut
  - für Produktion eher nicht geeignet, da man Denkprozesse nicht unbedingt zeigen will
- Tools:
  - langfuse
  - logfire
  - andere recherchieren
  - OTEL
	- Was ist überhaupt OTEL?
	- Für was kann man es einsetzen?
	- Wie hängen OTEL und LLM Tracing zusammen? Warum dann ein extra Tool statt eines Standard OTEL-Tools (hier auch kurze Übersicht über reine OTEL-Tools)
- wenn man im pydantic-Umfeld bleibt: logfire
  - eine Zeile Code
  - propietär
  - für kleine, private Projekte aber super (auch die freien Quotas)
- Tracing mit Langfuse
  - Instrumentierung
  - self-hosting
