---
{
  "schema": "wellmanifest.docs/document/v2",
  "id": "telemetry_and_probes_architecture",
  "kind": "service",
  "version": 1,
  "title": "Architektura Sond Telemetrycznych i Monitoringu SLA",
  "status": "accepted",
  "owner": "clonerd-com/status-clonerd-com",
  "scope": "repository",
  "updated": "2026-09-25",
  "source_revision": "6eafbad512d2bb4e8f04f259e6db964486d1e973",
  "priority": "P2",
  "evidence": ["openapi.yaml", "README.md", "src/index.html"]
}
---

# Architektura Sond Telemetrycznych i Monitoringu SLA

<!-- docs:section summary -->
## Cel i rezultat

Opis architektury zbierania metryk, wykonywania sond telemetrycznych i publikowania wskaźników SLA dla portalu `status.clonerd.com`. Model zapewnia całkowitą izolację portalu od awarii badanych mikroserwisów (fail-safe), brak poświadczeń użytkowników w ładunkach danych oraz minimalny narzut sieciowy.

<!-- docs:section details -->
## Zakres i rozwiązanie

### 1. Model Sondowania Usług

Sondy telemetryczne weryfikują dostępność i czas odpowiedzi poszczególnych komponentów ekosystemu:
- **`app.clonerd.com`** (`/healthz`): Dostępność interfejsu PWA i menedżera tożsamości.
- **`api.clonerd.com`** (`/healthz`): Osiągalność silnika CQRS i gRPC.
- **`user.clonerd.com`** (`/healthz`): Gotowość modułu autentykacji i WebAuthn.
- **`proxy.clonerd.com`** (`/health`): Dostępność bramki LiteLLM i połączeń do providerów modeli językowych.
- **`docs.clonerd.com`** (`/healthz`): Repozytorium dokumentacji.

### 2. Zasady Bezpieczeństwa Telemetrii

1. **Brak Danych Wrażliwych**: Odpowiedzi telemetryczne zawierają wyłącznie stan (`operational`, `degraded`, `outage`), kody statusu HTTP i czas odpowiedzi RTT w milisekundach. Monity LLM, tokeny i dane sesyjne są wykluczone.
2. **Odporność na Awarie (Fail-Safe)**: Portal statusowy jest w pełni statyczny i hostowany z pamięci podręcznej brzegowej. Awaria bazy PostgreSQL czy mikroserwisu API nie uniemożliwia wyświetlania strony statusu.
3. **CORS i Bezpieczeństwo Nagłówków**:
   - `Access-Control-Allow-Origin: *` dla odczytu `/status.json`.
   - `Cache-Control: public, max-age=30` dla ochrony serwera przed przeładowaniem zapytań.

<!-- docs:section validation -->
## Weryfikacja

1. Weryfikacja poprawności endpointów:
   ```bash
   curl -I http://127.0.0.1:8787/healthz
   ```
2. Test nagłówków odpowiedzi telemetrycznej:
   ```bash
   curl -i http://127.0.0.1:8787/status.json | grep -E "Cache-Control|Content-Type"
   ```

<!-- docs:section risks -->
## Ryzyka i następny krok

- **Ryzyko:** Przekroczenie limitu zapytań podczas zmasowanego odświeżania przez użytkowników w trakcie incydentu.
- **Mitygacja:** Buforowanie brzegowe Cloudflare Cache z czasem życia (TTL) 30 sekund.
- **Następny krok:** Dodanie automatycznego powiadamiania kanałem Webhook przy wykryciu degradacji.
